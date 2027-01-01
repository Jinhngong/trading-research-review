import Foundation
import PDFKit
import AppKit
let a = CommandLine.arguments
let doc = PDFDocument(url: URL(fileURLWithPath: a[1]))!
let page = doc.page(at: Int(a[2])!-1)!
let s = CGFloat(Double(a[3])!)
let b = page.bounds(for: .mediaBox)
let x0 = CGFloat(Double(a[4])!), y0 = CGFloat(Double(a[5])!), w = CGFloat(Double(a[6])!), h = CGFloat(Double(a[7])!)
let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: Int(w*s), pixelsHigh: Int(h*s), bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0)!
let ctx = NSGraphicsContext(bitmapImageRep: rep)!
let c = ctx.cgContext
c.setFillColor(NSColor.white.cgColor); c.fill(CGRect(x:0,y:0,width:w*s,height:h*s))
c.scaleBy(x: s, y: s); c.translateBy(x: -x0, y: -(b.height - y0 - h))
page.draw(with: .mediaBox, to: c)
try! rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: a[8]))
print(b)
