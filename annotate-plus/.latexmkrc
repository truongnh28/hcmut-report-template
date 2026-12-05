# The demos use XeLaTeX + fontspec (Latin Modern) so they do not depend on vntex.
# annotate-plus.sty itself works with pdfLaTeX, like the other templates.
$pdf_mode = 5;
$xelatex = 'xelatex -synctex=1 -interaction=nonstopmode -file-line-error %O %S';
$out_dir = 'out';
