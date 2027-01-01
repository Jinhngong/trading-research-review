import Foundation
import PDFKit
import AppKit
let a = CommandLine.arguments
let doc = PDFDocument(url: URL(fileURLWithPath: a[1]))!
for s in a[3...] {
    let n = Int(s)!
    let page = doc.page(at: n-1)!
    let b = page.bounds(for: .mediaBox)
    let scale: CGFloat = 2.0
    let img = page.thumbnail(of: NSSize(width: b.width*scale, height: b.height*scale), for: .mediaBox)
    let rep = NSBitmapImageRep(data: img.tiffRepresentation!)!
    try! rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: "\(a[2])_p\(n).png"))
}
