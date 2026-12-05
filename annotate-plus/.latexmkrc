# Demo dùng XeLaTeX + fontspec (Latin Modern) để không phụ thuộc vntex.
# Bản thân annotate-plus.sty chạy được với pdfLaTeX như các template khác.
$pdf_mode = 5;
$xelatex = 'xelatex -synctex=1 -interaction=nonstopmode -file-line-error %O %S';
$out_dir = 'out';
