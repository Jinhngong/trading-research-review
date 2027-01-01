import Foundation
import PDFKit
let a = CommandLine.arguments
let doc = PDFDocument(url: URL(fileURLWithPath: a[1]))!
print("PAGES", doc.pageCount)
for i in 0..<doc.pageCount {
    let p = doc.page(at: i)!
    print("=====PAGE \(i+1) \(p.bounds(for: .mediaBox))=====")
    print(p.string ?? "")
}
