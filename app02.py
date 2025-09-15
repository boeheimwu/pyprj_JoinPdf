from pypdf import PdfWriter

# pip install pypdf
def do_PDFmerge(pdfs_array, output):
    pdfWriter = PdfWriter()
    for i_pdf in pdfs_array:
        pdfWriter.append(i_pdf)

    with open(output, "wb") as f:
        pdfWriter.write(f)

def main():
    input_pdfs = ["file1.pdf", "file2.pdf"]
    output = "m_output.pdf"
    do_PDFmerge(input_pdfs, output)

# Using the special variable __name__
if __name__=="__main__":
    main()