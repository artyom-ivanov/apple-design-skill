import AppKit
let width = 780, height = 320
let bitmap = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: width, pixelsHigh: height, bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0)!
NSGraphicsContext.saveGraphicsState()
NSGraphicsContext.current = NSGraphicsContext(bitmapImageRep: bitmap)
NSColor.white.setFill()
NSRect(x: 0, y: 0, width: width, height: height).fill()
func text(_ value: String, _ x: CGFloat, _ y: CGFloat, _ size: CGFloat, _ color: NSColor) {
    (value as NSString).draw(at: NSPoint(x: x, y: y), withAttributes: [.font: NSFont.systemFont(ofSize: size), .foregroundColor: color])
}
text("Notes", 36, 220, 38, .black)
text("3 notes", 36, 145, 25, .darkGray)
text("Trip ideas", 36, 60, 29, .black)
NSColor.systemBlue.setStroke()
let square = NSBezierPath(roundedRect: NSRect(x: 692, y: 225, width: 33, height: 33), xRadius: 3, yRadius: 3)
square.lineWidth = 3
square.stroke()
let pencil = NSBezierPath()
pencil.move(to: NSPoint(x: 708, y: 239))
pencil.line(to: NSPoint(x: 734, y: 265))
pencil.lineWidth = 5
pencil.stroke()
NSColor.lightGray.setStroke()
let divider = NSBezierPath()
divider.move(to: NSPoint(x: 32, y: 126))
divider.line(to: NSPoint(x: 748, y: 126))
divider.lineWidth = 1
divider.stroke()
NSGraphicsContext.restoreGraphicsState()
try bitmap.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: "/tmp/hig-v2-evals/A01/toolbar.png"))
