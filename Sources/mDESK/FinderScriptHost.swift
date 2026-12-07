import Carbon
import mDESKCore
import Foundation

/// Les scripts du Finder tournent dans un processus auxiliaire (le binaire de mDESK lancé avec `--finder-helper`) :
/// compiler un NSAppleScript charge le moteur AppleScript (environ 14 Mo) pour toute la vie du processus, même une fois
/// le script libéré. L'auxiliaire est lancé au premier appel, sert les appels suivants, et s'arrête après 30 s sans appel ;
/// mDESK reste ainsi léger en permanence. Même binaire, même signature : l'autorisation d'automatisation du Finder est la même.
///
/// Échange par tubes : requête = [longueur][nom du gestionnaire][longueur][paramètres aplatis (AEFlattenDesc)] ;
/// réponse = [état][longueur][charge] (0 : résultat aplati, 1 : erreur AppleScript en JSON, 2 : échec de compilation).
enum FinderScriptWire {
    static func flatten(_ descriptor: NSAppleEventDescriptor) -> Data {
        guard let desc = descriptor.aeDesc else { return Data() }
        let size = AESizeOfFlattenedDesc(desc)
        var data = Data(count: size)
        let err = data.withUnsafeMutableBytes { buffer in
            AEFlattenDesc(desc, buffer.baseAddress!.assumingMemoryBound(to: CChar.self), size, nil)
        }
        return err == noErr ? data : Data()
    }

    static func unflatten(_ data: Data) -> NSAppleEventDescriptor? {
        guard !data.isEmpty else { return nil }
        var desc = AEDesc()
        let err = data.withUnsafeBytes { AEUnflattenDesc($0.baseAddress!, &desc) }
        guard err == noErr else { return nil }
        return NSAppleEventDescriptor(aeDescNoCopy: &desc)
    }

    static func frame(_ payload: Data) -> Data {
        var length = UInt32(payload.count).bigEndian
        return Data(bytes: &length, count: 4) + payload
    }

    /// Lit exactement `count` octets ; `nil` si le tube est fermé avant.
    static func read(_ handle: FileHandle, _ count: Int) -> Data? {
        var data = Data()
        while data.count < count {
            guard let chunk = try? handle.read(upToCount: count - data.count), !chunk.isEmpty else { return nil }
            data.append(chunk)
        }
        return data
    }

    static func readFrame(_ handle: FileHandle) -> Data? {
        guard let head = read(handle, 4) else { return nil }
        let length = Int(head.withUnsafeBytes { $0.load(as: UInt32.self) }.bigEndian)
        return length == 0 ? Data() : read(handle, length)
    }

    struct ScriptFailure: Codable { let code: Int; let message: String }
}

/// Côté auxiliaire : boucle requête / réponse sur l'entrée et la sortie standard, jusqu'à la fermeture de l'entrée.
enum FinderScriptHelper {
    @MainActor
    static func runIfRequested(_ arguments: [String]) -> Bool {
        guard arguments.contains("--finder-helper") else { return false }
        let input = FileHandle.standardInput, output = FileHandle.standardOutput
        var compileError: String?
        let script = NSAppleScript(source: FinderBridge.source)
        var error: NSDictionary?
        if script == nil || script?.compileAndReturnError(&error) != true {
            compileError = (error?[NSAppleScript.errorMessage] as? String) ?? L("bridge.creation")
        }
        while let nameData = FinderScriptWire.readFrame(input), let paramsData = FinderScriptWire.readFrame(input) {
            let handler = String(decoding: nameData, as: UTF8.self)
            let reply: (UInt8, Data)
            if let compileError {
                reply = (2, Data(compileError.utf8))
            } else if let script {
                reply = autoreleasepool { run(script, handler, FinderScriptWire.unflatten(paramsData) ?? .list()) }
            } else {
                reply = (2, Data())
            }
            var status = reply.0
            try? output.write(contentsOf: Data(bytes: &status, count: 1) + FinderScriptWire.frame(reply.1))
        }
        return true
    }

    @MainActor
    private static func run(_ script: NSAppleScript, _ handler: String, _ params: NSAppleEventDescriptor) -> (UInt8, Data) {
        let event = NSAppleEventDescriptor(eventClass: AEEventClass(kASAppleScriptSuite),
                                           eventID: AEEventID(kASSubroutineEvent),
                                           targetDescriptor: .currentProcess(),
                                           returnID: AEReturnID(kAutoGenerateReturnID),
                                           transactionID: AETransactionID(kAnyTransactionID))
        event.setDescriptor(NSAppleEventDescriptor(string: handler.lowercased()), forKeyword: AEKeyword(keyASSubroutineName))
        event.setDescriptor(params, forKeyword: AEKeyword(keyDirectObject))
        var error: NSDictionary?
        let result = script.executeAppleEvent(event, error: &error)
        if let error {
            let failure = FinderScriptWire.ScriptFailure(code: (error[NSAppleScript.errorNumber] as? Int) ?? 0,
                                                         message: (error[NSAppleScript.errorMessage] as? String) ?? "")
            return (1, (try? JSONEncoder().encode(failure)) ?? Data())
        }
        return (0, FinderScriptWire.flatten(result))
    }
}

/// Côté mDESK : lance l'auxiliaire à la demande et lui transmet les appels (bloquant, sur le thread principal, comme avant).
@MainActor
final class FinderScriptClient {
    static let idleDelay: TimeInterval = 30

    private var process: Process?
    private var toHelper: FileHandle?
    private var fromHelper: FileHandle?
    private var idleWork: DispatchWorkItem?

    func call(_ handler: String, _ params: NSAppleEventDescriptor) throws -> NSAppleEventDescriptor {
        idleWork?.cancel()
        defer { scheduleStop() }
        do {
            let (to, from) = try start()
            try to.write(contentsOf: FinderScriptWire.frame(Data(handler.utf8)) + FinderScriptWire.frame(FinderScriptWire.flatten(params)))
            guard let status = FinderScriptWire.read(from, 1), let payload = FinderScriptWire.readFrame(from) else {
                throw BridgeError.unexpectedResult(handler)
            }
            switch status.first {
            case 0:
                guard let result = FinderScriptWire.unflatten(payload) else { throw BridgeError.unexpectedResult(handler) }
                return result
            case 1:
                let failure = try? JSONDecoder().decode(FinderScriptWire.ScriptFailure.self, from: payload)
                throw BridgeError.script(code: failure?.code ?? 0, message: failure?.message ?? L("bridge.unknown"))
            default:
                stop()
                throw BridgeError.scriptCompile(String(decoding: payload, as: UTF8.self))
            }
        } catch let error as BridgeError {
            if case .unexpectedResult = error { stop() }
            throw error
        } catch {
            stop() // auxiliaire disparu (tube fermé) : relancé au prochain appel
            throw BridgeError.unexpectedResult(handler)
        }
    }

    private func start() throws -> (FileHandle, FileHandle) {
        if let process, process.isRunning, let toHelper, let fromHelper { return (toHelper, fromHelper) }
        stop()
        signal(SIGPIPE, SIG_IGN) // écrire vers un auxiliaire disparu doit échouer proprement, pas arrêter mDESK
        guard let executable = Bundle.main.executableURL else { throw BridgeError.scriptCompile(L("bridge.creation")) }
        let p = Process()
        p.executableURL = executable
        p.arguments = ["--finder-helper"]
        let inPipe = Pipe(), outPipe = Pipe()
        p.standardInput = inPipe
        p.standardOutput = outPipe
        p.standardError = FileHandle.nullDevice
        try p.run()
        process = p
        toHelper = inPipe.fileHandleForWriting
        fromHelper = outPipe.fileHandleForReading
        return (inPipe.fileHandleForWriting, outPipe.fileHandleForReading)
    }

    private func scheduleStop() {
        let work = DispatchWorkItem { [weak self] in MainActor.assumeIsolated { self?.stop() } }
        idleWork = work
        DispatchQueue.main.asyncAfter(deadline: .now() + Self.idleDelay, execute: work)
    }

    /// Fermer l'entrée de l'auxiliaire le fait sortir de sa boucle.
    func stop() {
        idleWork?.cancel(); idleWork = nil
        try? toHelper?.close()
        if let p = process, p.isRunning {
            DispatchQueue.global(qos: .utility).asyncAfter(deadline: .now() + 2) { if p.isRunning { p.terminate() } }
        }
        process = nil; toHelper = nil; fromHelper = nil
    }
}
