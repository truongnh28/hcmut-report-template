# annotate-plus

Color and annotate individual terms of an equation. One self-contained file: it embeds [`annotate-equations`](https://github.com/st--/annotate-equations) v0.2.2 (ST John) and adds the layouts from [`annotated_latex_equations`](https://github.com/synercys/annotated_latex_equations) (Sibin Mohan) as reusable commands. No other annotate package needs to be installed; if a document also loads `annotate-equations`, the embedded copy steps aside.

`annotate-plus.sty` is already copied into `report-assignment/`, `report-thesis/` and `slides/` and loaded in each preamble, so every template can use it directly (also on Overleaf, where each folder is uploaded alone).

| File | Content |
|---|---|
| `annotate-plus.sty` | the package (source of truth; the copies in the template folders must stay identical) |
| `demo.tex` / `demo.pdf` | every command, with the repo each idea comes from |
| `demo-beamer.tex` / `demo-beamer.pdf` | annotations revealed step by step with `\onslide` |

Build the demos: `latexmk demo.tex` (XeLaTeX, so the demo does not need `vntex`). The package itself works with pdfLaTeX, XeLaTeX and LuaLaTeX, in `article`, `book` and `beamer`.

## Commands

From `annotate-equations` (embedded unchanged):

| Command | Effect |
|---|---|
| `\eqnmarkbox[color]{node}{term}` | colored background, names the term `node` |
| `\eqnmark[color]{node}{term}` | colored text, no background |
| `\annotate[opts]{above\|below,left\|right}{node[,node2,...]}{label}` | label with an elbow arrow; several nodes share one label |
| `\annotatetwo[opts]{above\|below}{node1}{node2}{label}` | one label linking two occurrences |

Added by `annotate-plus`:

| Command | Effect | Idea from |
|---|---|---|
| `\eqnmarkboxdark[color]{node}{term}` | dark background | synercys `\highlightdark` |
| `\eqnmarkrel[color]{node}{=}` | marks a relation (`=`, `\leq`, ...) and keeps its spacing | known issue of annotate-equations |
| `\annotatebrace[opts]{above\|below}{first}{last}{label}` | brace over a group of terms, multi-line label with `\\` | synercys `\overbrace{...}^{\substack{...}}` |
| `\annotateat[opts]{node}{anchor}{dx,dy}{label}` | label at a free offset, elbow arrow drawn to it | synercys `\path (n.north) ++(dx,dy) node ...` |
| `\annotatecurve[bend]{node}{anchor}{dx,dy}{label}` | label at a free offset, curved arrow | new |
| `\annotategroup[color]{n1,n2,...}{above\|below\|left\|right}{label}` | dashed box around several terms | new |
| `\eqnterm{node}{text}` | prose in the same color as the term | new (Stuart Riffle's colored DFT) |

Labels, arrows and braces take the color of the node they point to. Colorblind-safe colors (Okabe–Ito): `apBlue`, `apOrange`, `apGreen`, `apVermilion`, `apPurple`, `apSky`, `apYellow`.

## Minimal example

```latex
\vspace{2em}
\begin{equation*}
  \eqnmarkbox[apBlue]{post}{P(\theta \mid x)}
  = \frac{\eqnmarkbox[apVermilion]{lik}{P(x \mid \theta)}\,\eqnmarkbox[apGreen]{prior}{P(\theta)}}
         {\eqnmark[apPurple]{evid}{P(x)}}
\end{equation*}
\annotate[yshift=1em]{above,left}{post}{posterior}
\annotate[yshift=1em]{above,right}{lik}{likelihood}
\annotate[yshift=-0.6em]{below,right}{prior}{prior}
\vspace{2em}
```

## Rules

- Compile at least twice (`latexmk` does this). Labels sit in the wrong place after the first run.
- Annotations are overlays and take no space: leave room with `\vspace` above and below the equation.
- Every node name must be unique in the document.
- Mark a closing delimiter (`\eqnmark{rp}{\biggr)}`) when a brace must clear a tall group.
- Style for the whole document: `\tikzset{annotate plus/arrow/.style={...}}`, `annotate plus/text`, `annotate plus/brace`, `annotate plus/group`; the original keys `annotate equations/arrow` and `annotate equations/text` still work.

## License

MIT. Embeds `annotate-equations` v0.2.2 (MIT, © 2022 ST John). Layouts reimplemented from `annotated_latex_equations` (MIT, © Sibin Mohan). Full notice at the end of `annotate-plus.sty`.
