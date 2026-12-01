// Classifica janelas de áudio local com o classificador genérico Apple SoundAnalysis.
import Foundation
import SoundAnalysis

final class Observer: NSObject, SNResultsObserving {
    var windows: [[String: Any]] = []
    var failure: Error?

    func request(_ request: SNRequest, didProduce result: SNResult) {
        guard let result = result as? SNClassificationResult else { return }
        windows.append([
            "inicio_s": result.timeRange.start.seconds,
            "duracao_s": result.timeRange.duration.seconds,
            "classes": result.classifications.prefix(5).map {
                ["classe": $0.identifier, "score": $0.confidence] as [String: Any]
            },
        ])
    }

    func request(_ request: SNRequest, didFailWithError error: Error) {
        failure = error
    }

    func requestDidComplete(_ request: SNRequest) {}
}

guard CommandLine.arguments.count == 3 else {
    fputs("Uso: classificar-sons AUDIO_PCM OUTPUT_JSON\n", stderr)
    exit(2)
}

do {
    let audio = URL(fileURLWithPath: CommandLine.arguments[1])
    let destination = URL(fileURLWithPath: CommandLine.arguments[2])
    let analyzer = try SNAudioFileAnalyzer(url: audio)
    let request = try SNClassifySoundRequest(classifierIdentifier: .version1)
    request.overlapFactor = 0.5
    let observer = Observer()
    try analyzer.add(request, withObserver: observer)
    analyzer.analyze()
    if let failure = observer.failure { throw failure }
    let data = try JSONSerialization.data(withJSONObject: [
        "modelo": "Apple SoundAnalysis SNClassifierIdentifier.version1",
        "sobreposicao": request.overlapFactor,
        "janela_s": request.windowDuration.seconds,
        "janelas": observer.windows,
    ], options: [.prettyPrinted, .sortedKeys])
    try data.write(to: destination, options: .atomic)
} catch {
    fputs("\(error)\n", stderr)
    exit(1)
}
