                                      # EXERCISE 8 #  
                                      
                                    # MERGE THE PDF #
                                    
                                    
'''pypdf :- pypdf is a free and open-source pure-python PDF library capable 
of splitting,merging,cropping and transforming the pages of PDF files.It can 
also add custom data, viewing options, and passwords to PDF files. pypdf can
retrieve text and metadata from PDFs as well.'''

import os
from pypdf import PdfWriter

folder = "EX8"
files = os.listdir(folder)
print(files)
merger = PdfWriter()    

for pdf in files:
    if pdf.endswith(".pdf"):  
        merger.append(os.path.join(folder, pdf))
merger.write("AllMerged.pdf")

    