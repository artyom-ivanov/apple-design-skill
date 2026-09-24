#!/usr/bin/env swift
import Foundation

// Contrast for opaque sRGB colors; no implicit platform or text threshold.
func luminance(_ color: String) -> Double? {
    let digits = Array(color.dropFirst().utf8)
    guard color.first == "#", [3, 6].contains(digits.count),
          digits.allSatisfy({ (48...57).contains($0) || (65...70).contains($0) || (97...102).contains($0) })
    else { return nil }
    let hex = String(decoding: digits.count == 3 ? digits.flatMap { [$0, $0] } : digits, as: UTF8.self)
    guard let value = UInt32(hex, radix: 16) else { return nil }
    let channels = [16, 8, 0].map { shift -> Double in
        let c = Double((value >> shift) & 255) / 255
        return c <= 0.04045 ? c / 12.92 : pow((c + 0.055) / 1.055, 2.4)
    }
    return channels[0] * 0.2126 + channels[1] * 0.7152 + channels[2] * 0.0722
}

func contrast(_ foreground: String, _ background: String) -> Double? {
    guard let a = luminance(foreground), let b = luminance(background) else { return nil }
    return (max(a, b) + 0.05) / (min(a, b) + 0.05)
}

func fail(_ message: String) -> Never {
    FileHandle.standardError.write(Data((message + "\n").utf8))
    exit(2)
}

let usage = "Usage: swift contrast.swift '#RGB' '#RRGGBB' [--threshold 4.5]\n       swift contrast.swift --self-test"
let args = Array(CommandLine.arguments.dropFirst())
if args == ["--help"] || args == ["-h"] {
    print(usage)
    exit(0)
}
if args == ["--self-test"] {
    precondition(contrast("#000", "#fff") == 21)
    precondition(contrast("#fff", "#fff") == 1)
    precondition(contrast("#ABC", "#123456") == contrast("#123456", "#AABBCC"))
    precondition(abs(contrast("#777", "#fff")! - 4.47808945) < 1e-8)
    precondition(contrast("#777", "#fff")! < 4.5 && contrast("#767676", "#fff")! > 4.5)
    for color in ["", "#FFFFFF80", "#FFFF", "label", "#GGGGGG", "#１２３", "#+12"] {
        precondition(luminance(color) == nil, "Accepted invalid color: \(color)")
    }
    print("Contrast checks passed")
    exit(0)
}
guard args.count == 2 || (args.count == 4 && args[2] == "--threshold") else { fail(usage) }
var threshold: Double?
if args.count == 4 {
    guard let value = Double(args[3]), value.isFinite, (1...21).contains(value) else {
        fail("Threshold must be finite and between 1 and 21")
    }
    threshold = value
}
guard let ratio = contrast(args[0], args[1]) else {
    fail("Use opaque sRGB #RGB or #RRGGBB, not alpha, semantic tokens, or material names")
}
let result: [String: Any] = [
    "foreground": args[0], "background": args[1], "color_space": "opaque sRGB",
    "ratio": ratio, "threshold": threshold.map { $0 as Any } ?? NSNull(),
    "meets_threshold": threshold.map { (ratio >= $0) as Any } ?? NSNull(),
    "scope": "Only these two colors; not an overall HIG compliance result"
]
do {
    let data = try JSONSerialization.data(withJSONObject: result, options: [.prettyPrinted, .sortedKeys])
    print(String(decoding: data, as: UTF8.self))
} catch {
    fail("Could not encode contrast result: \(error)")
}
