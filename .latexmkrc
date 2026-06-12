# Intermediate files go to build/; final PDF goes to public/.
# Usage: latexmk -pdf decorated_qsg.tex   (output lands in public/decorated_qsg.pdf)
$aux_dir = 'build';
$out_dir = 'public';

# Use pdflatex; switch to lualatex/xelatex here if a doc needs minted/fontspec.
$pdf_mode = 1;

# -synctex and -interaction so editor reverse-search works and builds don't hang.
set_tex_cmds('-synctex=1 -interaction=nonstopmode -file-line-error %O %S');

# minted writes a cache dir; keep it under build/ too.
$pdflatex = 'pdflatex %O -shell-escape %S';
