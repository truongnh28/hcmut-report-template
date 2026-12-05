$force_mode = 1;
$pdf_mode = 1;
$pdflatex = 'pdflatex -synctex=1 -interaction=nonstopmode -file-line-error %O %S';
$out_dir = 'out';
$max_repeat = 20;
# \include writes chapter/*.aux, frontmatter/*.aux, ... inside out/; pdflatex cannot create those folders itself.
use File::Path qw(make_path);
make_path(map { "$out_dir/$_" } qw(frontmatter chapter appendix));
