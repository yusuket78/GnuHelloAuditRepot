import PDFKit
let doc = PDFDocument(url: URL(fileURLWithPath:"input/GNU_Coding_Standards.pdf"))!
for i in 0..<doc.pageCount {
    let lines = doc.page(at:i)!.string!.components(separatedBy:"\n").filter { !$0.trimmingCharacters(in:.whitespaces).isEmpty }
    for (j,s) in lines.enumerated() { print("\(i+1).\(j+1)\t\(s)") }
}
