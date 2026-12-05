# annotate-plus — color and annotate parts of an equation

**English** | [Tiếng Việt](README.vi.md)

`annotate-plus` colors individual terms of a LaTeX equation and attaches labels, arrows, braces or boxes to exactly those terms. Each label takes the color of its term.

![Example: Bayes' rule with four labels](images/en/ex01-quickstart.png)

The package is **a single file** (`annotate-plus.sty`). It embeds [`annotate-equations`](https://github.com/st--/annotate-equations) v0.2.2 by ST John and adds the layouts of [`annotated_latex_equations`](https://github.com/synercys/annotated_latex_equations) by Sibin Mohan as reusable commands. It only needs TikZ, xcolor and tikzpagenodes, which ship with TeX Live, MiKTeX and Overleaf.

## Contents

1. [Quick start](#1-quick-start)
2. [How it works](#2-how-it-works)
3. [Marking terms](#3-marking-terms)
4. [Annotating](#4-annotating)
5. [Colors](#5-colors)
6. [Customizing the look](#6-customizing-the-look)
7. [Use in each template and on Overleaf](#7-use-in-each-template-and-on-overleaf)
8. [Layout tips](#8-layout-tips)
9. [Troubleshooting](#9-troubleshooting)
10. [Cheat sheet](#10-cheat-sheet)
11. [Folder layout and updating the package](#11-folder-layout-and-updating-the-package)
12. [Credits and license](#12-credits-and-license)

---

## 1. Quick start

### Installation

| You are using | What to do |
|---|---|
| A template in this repo (`report-assignment/`, `report-thesis/`, `slides/`) | Nothing. The `.sty` file is already in the folder and the preamble already has `\usepackage{annotate-plus}` |
| Another LaTeX project | Copy `annotate-plus.sty` next to the main `.tex` file and add `\usepackage{annotate-plus}` to the preamble |
| Overleaf | Upload `annotate-plus.sty` to the same folder as the main file and add `\usepackage{annotate-plus}` |

Engines: pdfLaTeX, XeLaTeX, LuaLaTeX. Classes: `article`, `book`, `report`, `beamer`.

### Three steps

1. **Mark the terms** in the equation with `\eqnmark` or `\eqnmarkbox`, giving each term a node name.
2. **Call the annotation commands** (`\annotate`, `\annotatebrace`, ...) *right after* `\end{equation}`, pointing to those node names.
3. **Leave room** with `\vspace` above and below, then **compile twice**. `latexmk` runs as many passes as needed.

```latex
\vspace{2em}
\begin{equation*}
  \eqnmarkbox[apBlue]{post}{P(\theta \mid x)}
  = \frac{\eqnmarkbox[apVermilion]{lik}{P(x \mid \theta)}\,
          \eqnmarkbox[apGreen]{prior}{P(\theta)}}
         {\eqnmark[apPurple]{evid}{P(x)}}
\end{equation*}
\annotate[yshift=1em]{above,left}{post}{posterior}
\annotate[yshift=1em]{above,right}{lik}{likelihood}
\annotate[yshift=-0.6em]{below,right}{prior}{prior}
\annotate[yshift=-0.6em]{below,left}{evid}{evidence}
\vspace{2em}
```

The result is the picture at the top of this page.

---

## 2. How it works

- `\eqnmark[color]{name}{term}` colors the term and places a **TikZ node** called `name` on it. The color is stored under that name.
- The `\annotate…` commands draw labels and arrows on an **overlay** and connect them to nodes by name. Labels, arrows and braces take the stored color of their node.
- A node's position is only known after the first compile, when it is written to the `.aux` file. Therefore:
  - **1st run**: labels may be misplaced or pile up in a page corner.
  - **2nd run**: labels land in the right place.
- The overlay **takes no space** on the page: labels can cover nearby text unless you leave room with `\vspace`.

---

## 3. Marking terms

| Command | Looks like | Use for |
|---|---|---|
| `\eqnmark[color]{name}{term}` | Colored text, no background | Short terms, or several terms side by side |
| `\eqnmarkbox[color]{name}{term}` | Light colored background | Main terms that should stand out |
| `\eqnmarkboxdark[color]{name}{term}` | Dark colored background | The single most important term |
| `\eqnmarkrel[color]{name}{=}` | Colored text, keeps relation spacing | `=`, `\leq`, `\approx`, `\in`, ... |
| `\eqnmarkboxrel[color]{name}{=}` | Light background, keeps relation spacing | Same, with background |

Arguments:

| Argument | Required | Meaning |
|---|---|---|
| `[color]` | No | Any xcolor color (`apBlue`, `red`, `NavyBlue!80`, ...). Empty means the current text color |
| `{name}` | Yes | Node name, **unique across the whole document**. Use letters, digits, `-`, `_` |
| `{term}` | Yes | Math content. Font size is correct in display, inline, superscripts and subscripts |

```latex
\begin{equation*}
  \eqnmark[apBlue]{a}{\alpha} + \eqnmarkbox[apGreen]{b}{\beta}
  + \eqnmarkboxdark[apOrange]{c}{\gamma}
\end{equation*}
\annotate[yshift=1em]{above,left}{a}{\texttt{\textbackslash eqnmark}: colored text}
\annotate[yshift=-1em]{below,left}{b}{\texttt{\textbackslash eqnmarkbox}: light background}
\annotate[yshift=1em]{above,right}{c}{\texttt{\textbackslash eqnmarkboxdark}: dark background}
```

![Three marking styles](images/en/ex02-mark-styles.png)

**Relations (`=`, `\leq`, ...) need `\eqnmarkrel`.** With `\eqnmark`, TeX no longer knows the symbol is a relation, so the spacing around it is wrong:

```latex
\begin{equation*}
  a \eqnmark[apVermilion]{bad}{=} b
  \qquad\qquad
  a \eqnmarkrel[apGreen]{good}{=} b
\end{equation*}
\annotate[yshift=-1em]{below,left}{bad}{\texttt{\textbackslash eqnmark}: wrong spacing}
\annotate[yshift=-1em]{below,right}{good}{\texttt{\textbackslash eqnmarkrel}: correct spacing}
```

![eqnmark versus eqnmarkrel](images/en/ex09-rel.png)

---

## 4. Annotating

Every annotation command goes **after** `\end{equation}` (or `\]`, `\end{align}`, ...), never inside the math environment.

### 4.1 `\annotate` — label with an elbow arrow

```
\annotate[TikZ options]{position}{node1[,node2,...]}{label}
```

| Argument | Values | Meaning |
|---|---|---|
| `[TikZ options]` | `yshift=1em`, `xshift=-2em`, `text width=3cm`, ... | Passed to the label node. `yshift` sets the distance from the equation |
| `{position}` | `above` / `below` | Label above / below the equation |
| | `left` / `right` | Label extends to the left / right of the term |
| | `label above` / `label below` | Arrow meets the bottom / top edge of the label. Use `label below` for multi-line labels underneath |
| `{node1,node2,...}` | One or more node names | Each node gets its own arrow to the same label. Color follows the first node |
| `{label}` | Text, may contain `$...$` | Break lines with `\\` |

```latex
\begin{equation*}
  \eqnmark[apVermilion]{x1}{x} + 2\,\eqnmark[apVermilion]{x2}{x}
  = \eqnmarkbox[apBlue]{y}{y}
\end{equation*}
\annotate[yshift=1em]{above,right}{x1,x2}{same variable}
\annotate[yshift=-1em]{below,left,label below}{y}{result\\(two-line label)}
```

![annotate with several nodes and a two-line label](images/en/ex03-annotate.png)

### 4.2 `\annotatetwo` — one label linking two occurrences

```
\annotatetwo[TikZ options]{above|below}{node1}{node2}{label}
```

The label sits between the two nodes with a double-headed arrow. Use it when the same variable appears on both sides.

```latex
\begin{equation*}
  \Pr[\mathcal{R}(\eqnmarkbox[apVermilion]{t1}{\tau_i}) \in \mathcal{S}]
  \leq e^{\epsilon}\,
  \Pr[\mathcal{R}(\eqnmarkbox[apVermilion]{t2}{\tau_i'}) \in \mathcal{S}]
\end{equation*}
\annotatetwo[yshift=1.2em]{above}{t1}{t2}{neighboring tasks}
```

![annotatetwo](images/en/ex04-annotatetwo.png)

### 4.3 `\annotatebrace` — brace over a group of terms

```
\annotatebrace[TikZ options for the label]{above|below}{first node}{last node}{label}
```

- The brace spans from the left edge of `first node` to the right edge of `last node`. Its height follows the taller of the two.
- Color follows `first node`. Break label lines with `\\`.
- When the group contains something tall (a fraction, big parentheses), **mark the closing delimiter** as `last node`, e.g. `\eqnmark[...]{rp}{\biggr)}`, so the brace clears it.

```latex
\begin{equation*}
  \mathrm{Attention}(Q,K,V) =
  \eqnmark[apBlue]{sm}{\mathrm{softmax}}
  \biggl( \frac{Q K^{\top}}{\sqrt{d_k}} \eqnmark[apBlue]{rp}{\biggr)}
  \eqnmarkbox[apPurple]{v}{V}
\end{equation*}
\annotatebrace{below}{sm}{rp}{weight matrix\\(each row sums to 1)}
\annotate[yshift=1em]{above,right}{v}{values}
```

![annotatebrace](images/en/ex05-brace.png)

### 4.4 `\annotateat` — freely placed label to avoid overlaps

```
\annotateat[TikZ options for the label]{node}{anchor}{dx,dy}{label}
```

| Argument | Meaning |
|---|---|
| `{anchor}` | Point on the term the arrow touches: `north`, `south`, `east`, `west`, `north east`, ... |
| `{dx,dy}` | Label center relative to the anchor, e.g. `{-2.2cm,1.6em}`. Negative `dx` puts the label on the left |

The elbow arrow connects to the nearest side of the label automatically. Use it when terms are packed tightly and `\annotate` labels collide.

```latex
\begin{equation*}
  X_i = \frac{1}{\sum_{i=1}^{\eqnmarkbox[apPurple]{n}{N}}
                 \sum_{j=1}^{\eqnmarkbox[apBlue]{mi}{M_i}}
                 \tfrac{\eqnmarkbox[apVermilion]{lij}{l_i^j}}
                       {\eqnmarkbox[apGreen]{lmax}{l^{\max}}}}
\end{equation*}
\annotateat{n}{north}{-2.2cm,1.6em}{number of objects}
\annotateat{mi}{north}{2.6cm,2.4em}{number of other objects}
\annotateat{lij}{north}{2.4cm,1.0em}{size of the $j$-th service}
\annotateat{lmax}{south}{-2.6cm,-1.6em}{maximum size}
```

![annotateat](images/en/ex06-annotateat.png)

### 4.5 `\annotatecurve` — curved arrow

```
\annotatecurve[bend]{node}{anchor}{dx,dy}{label}
```

Same arguments as `\annotateat`. `[bend]` defaults to `bend left=30`; you can pass `bend right=40`, `out=90,in=0`, ... If the curve bulges the wrong way, swap `left` and `right`.

```latex
\begin{equation*}
  \mathcal{L} = \eqnmarkbox[apGreen]{ce}{-\textstyle\sum_i y_i \log \hat{y}_i}
              + \eqnmarkbox[apOrange]{reg}{\lambda \lVert w \rVert^2}
\end{equation*}
\annotatecurve{reg}{north}{1.9cm,0.9cm}{regularization}
\annotatecurve[bend left=30]{ce}{south}{-2.0cm,-0.8cm}{cross-entropy}
```

![annotatecurve](images/en/ex07-curve.png)

### 4.6 `\annotategroup` and `\eqnterm` — group box, matching prose

```
\annotategroup[color]{node1,node2,...}{above|below|left|right}{label}
\eqnterm{node}{text}
```

- `\annotategroup` draws a dashed box around the nodes with the label next to it. The default color is `gray`, so pass a color to match the terms.
- `\eqnterm` colors a piece of running text with the node's color, so readers can link the explanation to the term.

```latex
\begin{equation*}
  \eqnmarkbox[apBlue]{Xk}{X_k}
  = \eqnmark[apVermilion]{sum}{\sum_{n=0}^{N-1}}
    \eqnmarkbox[apGreen]{xn}{x_n}\;\;
    \eqnmark[apPurple]{e}{e^{-i 2\pi}}
    \eqnmarkboxdark[apOrange]{k}{k}\,
    \eqnmark[apPurple]{nN}{\tfrac{n}{N}}
\end{equation*}
\annotategroup[apPurple]{e,k,nN}{above}{spin around the circle}

To find \eqnterm{Xk}{the energy at frequency $k$},
\eqnterm{e}{spin the signal around a circle} \eqnterm{k}{at speed $k$}
and \eqnterm{sum}{average} \eqnterm{xn}{the sample points}.
```

![annotategroup and eqnterm](images/en/ex08-group-term.png)

### 4.7 Long labels: automatic wrapping, no margin overflow

Every annotation command keeps its label inside the text area of the page, with no extra argument:

- A label that fits stays on one line, as before.
- A label longer than the space between the term and the margin wraps within that space.
- With `\annotate`: if the requested side (`left`/`right`) is narrower than `\apwrapminwidth` (default `3cm`) and the other side is wider, the label switches sides.
- `\\` still forces a line break where you want one.

```latex
\begin{equation*}
  \eqnmarkbox[apBlue]{ldoc}{\mathcal{L}_{doc} = \mathrm{InfoNCE}(\mathbf{d}, \mathbf{t}_{tgt})},
  \qquad
  \eqnmarkbox[apOrange]{lsrc}{\mathcal{L}_{src} = \mathrm{InfoNCE}(\mathbf{s}, \mathbf{t}_{src})}
\end{equation*}
\annotate[yshift=1em]{above,left}{ldoc}{aligns the target product (on in every Align variant)}
\annotate[yshift=-1em]{below,right}{lsrc}{aligns the source product (two-pass variants only)}
```

![Long labels wrap; dashed lines are the text-area edges](images/en/ex10-wrap.png)

The dashed lines in the picture mark the left and right edges of the text area (drawn for illustration only).

### 4.8 Which command to use

| Situation | Command |
|---|---|
| Explain one term | `\annotate` |
| Same variable in two places | `\annotatetwo`, or `\annotate` with a node list |
| Explain what a whole group means | `\annotatebrace` |
| Crowded equation, labels collide | `\annotateat` |
| Label must sit far away and an elbow would cross the equation | `\annotatecurve` |
| Several terms belong to one concept | `\annotategroup` |
| Explanatory paragraph under the equation | `\eqnterm` |

---

## 5. Colors

The built-in Okabe–Ito palette stays distinguishable for colorblind readers, and the colors stay apart in black-and-white print.

![Palette](images/en/palette.png)

- Any xcolor color works: `red`, `blue!70`, `NavyBlue` (needs `\usepackage[dvipsnames]{xcolor}` before `annotate-plus`), ...
- Assign **colors by meaning** so the whole document stays consistent. Keep one color per concept throughout:

```latex
\colorlet{cLoss}{apGreen}
\colorlet{cReg}{apOrange}
...
\eqnmarkbox[cLoss]{ce}{...}
```

---

## 6. Customizing the look

Put these in the preamble, after `\usepackage{annotate-plus}`. They apply to the whole document.

| To change | Command |
|---|---|
| Label font and size | `\renewcommand{\eqnannotationfont}{\sffamily\scriptsize}` |
| Strength of the `\eqnmarkbox` background (default 17) | `\renewcommand{\eqnhighlightshade}{25}` |
| Background shrinks to the glyph height (default: all backgrounds equal height) | `\renewcommand{\eqnhighlightheight}{}` |
| Arrows of `\annotate`, `\annotatetwo`, `\annotateat`, `\annotatecurve` | `\tikzset{annotate equations/arrow/.style={thick}}` |
| Arrows of `\annotateat`, `\annotatecurve` only | `\tikzset{annotate plus/arrow/.style={->, >=latex, thick}}` |
| Label text of `\annotatebrace`, `\annotateat`, `\annotatecurve`, `\annotategroup` | `\tikzset{annotate plus/text/.append style={font=\sffamily\scriptsize}}` |
| Brace | `\tikzset{annotate plus/brace/.append style={decoration={amplitude=7pt}}}` |
| Group box | `\tikzset{annotate plus/group/.append style={solid, rounded corners=1pt}}` |
| Gap brace ↔ equation, brace ↔ label | `\renewcommand{\apbracegap}{5pt}`, `\renewcommand{\aplabelgap}{6pt}` |
| Turn off wrapping and side switching (whole document, or inside a `{...}` group) | `\apwrapfalse` |
| Minimum gap between a label and the text-area edge (default `2pt`) | `\renewcommand{\apwrapmargin}{5pt}` |
| Width below which `\annotate` switches sides (default `3cm`) | `\renewcommand{\apwrapminwidth}{4cm}` |

To adjust a single label, pass TikZ options to that command: `\annotate[yshift=2em, text width=4cm]{...}`.

---

## 7. Use in each template and on Overleaf

### `report-thesis/`, `report-assignment/`

Use it as in the examples above inside `equation`, `equation*`, `align`, `align*`. With `align`, put every annotation command after `\end{align}`.

### `slides/` (Beamer)

Wrap each annotation command in `\onslide<n->{...}` to reveal labels step by step. On slides, set equations in `\Large` so they are readable. `demo-beamer.tex` has the same frame with Vietnamese labels:

```latex
\begin{frame}{Scaled dot-product attention}
  \centering\Large
  \vspace{2.5em}
  \[
    \mathrm{Attention}(Q,K,V) =
    \eqnmark[apBlue]{sm}{\mathrm{softmax}}
    \biggl( \frac{\eqnmarkbox[apOrange]{q}{Q}\,\eqnmarkbox[apOrange]{kt}{K^{\top}}}
                 {\eqnmarkbox[apGreen]{dk}{\sqrt{d_k}}}
    \eqnmark[apBlue]{rp}{\biggr)}
    \eqnmarkbox[apPurple]{v}{V}
  \]
  \onslide<2->{\annotatetwo[yshift=1.2em]{above}{q}{kt}{query–key similarity}}
  \onslide<3->{\annotatecurve[bend left=25]{dk}{east}{2.9cm,-0.6cm}{keeps softmax from\\saturating for large $d_k$}}
  \onslide<4->{\annotatebrace{below}{sm}{rp}{attention weights}}
  \onslide<5->{\annotateat{v}{north}{1.4cm,1.4em}{values}}
\end{frame}
```

### Overleaf

Every template folder already contains a copy of `annotate-plus.sty`. Upload the whole folder and it works. Overleaf compiles as many times as needed by itself.

---

## 8. Layout tips

- **Leave room.** About `\vspace{2em}` per row of labels above or below the equation; two-line labels need about `3em`.
- **Alternate sides.** For neighboring terms, alternate `above`/`below` and `left`/`right` so labels do not overlap.
- **Few labels per equation.** Too many labels make an equation hard to read. Split it into two equations, or explain in prose with `\eqnterm`.
- **Prefix node names per equation**, e.g. `bayes-post`, `att-q`, to avoid clashes across chapters.
- **Superscripts and subscripts.** The box padding widens indices. Set the padding to 0 inside the index:

  ```latex
  a_{\setlength{\fboxsep}{0pt}\eqnmark[apBlue]{idx}{i}}
  ```

- **Two equations side by side.** Put each equation in its own `minipage`, together with its `\vspace` and its annotation commands (see section 6 of `demo.pdf`).
- **Inside a `figure`.** Wrapping the equation and its annotations in a `figure` keeps them together and gives them a caption.

---

## 9. Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| Labels misplaced or piled up in a page corner | Only one compile so far | Compile once more, or use `latexmk` |
| `Package pgf Error: No shape named 'xxx' is known` | Node name misspelled in the annotation command, or the command comes before the equation | Check the name and put the command after `\end{equation}` |
| Labels cover the text above or below | The overlay takes no space | Add `\vspace{2em}` before or after the equation |
| A label still runs into the margin | The label is moved with `xshift`, or `tikzpagenodes` is missing (the log warns `tikzpagenodes.sty not found`) | Drop the `xshift`, or install `tikzpagenodes` |
| A label is squeezed into a narrow column | The term sits near the margin and both sides are narrow | Place the label in a wider spot with `\annotateat`, or shorten it |
| Two labels overlap | Neighboring terms annotated in the same direction | Swap `left`/`right` or `above`/`below`, increase `yshift`, or use `\annotateat` |
| Wrong spacing around `=`, `\leq` | `\eqnmark` used on a relation | Use `\eqnmarkrel` / `\eqnmarkboxrel` |
| Index is stretched | Box padding | `\setlength{\fboxsep}{0pt}` inside the index (section 8) |
| `\annotatebrace` brace overlaps a fraction | The brace height follows the first and last node only | Mark the big closing delimiter as `last node` |
| Label or arrow is black | Node created with `\tikzmarknode` instead of `\eqnmark*`, so no color is stored | Use `\eqnmark` / `\eqnmarkbox` |
| `File 'annotate-plus.sty' not found` | The file is not next to the main `.tex` (common on Overleaf) | Copy `annotate-plus.sty` into the same folder |
| The document also loads `\usepackage{annotate-equations}` | — | No error: `annotate-plus` defers to a copy loaded earlier, and turns a later load into a no-op |

---

## 10. Cheat sheet

| Command | Syntax |
|---|---|
| Mark, colored text | `\eqnmark[color]{name}{term}` |
| Mark, light background | `\eqnmarkbox[color]{name}{term}` |
| Mark, dark background | `\eqnmarkboxdark[color]{name}{term}` |
| Mark a relation | `\eqnmarkrel[color]{name}{=}` / `\eqnmarkboxrel[color]{name}{=}` |
| Label | `\annotate[opts]{above\|below,left\|right[,label below]}{name[,name2]}{label}` |
| Label linking two nodes | `\annotatetwo[opts]{above\|below}{name1}{name2}{label}` |
| Brace | `\annotatebrace[opts]{above\|below}{first}{last}{label}` |
| Free label | `\annotateat[opts]{name}{anchor}{dx,dy}{label}` |
| Curved arrow | `\annotatecurve[bend]{name}{anchor}{dx,dy}{label}` |
| Group box | `\annotategroup[color]{name1,name2,...}{above\|below\|left\|right}{label}` |
| Matching prose | `\eqnterm{name}{text}` |
| Turn off wrapping | `\apwrapfalse` |
| Built-in colors | `apBlue`, `apOrange`, `apGreen`, `apVermilion`, `apPurple`, `apSky`, `apYellow` |

---

## 11. Folder layout and updating the package

```
annotate-plus/
├── annotate-plus.sty            source of the package
├── README.md / README.vi.md     this guide (English / Tiếng Việt)
├── demo.tex / demo.pdf          every command, with the repo each idea comes from
├── demo-beamer.tex / .pdf       annotations revealed step by step with \onslide
├── .latexmkrc                   builds the demos with XeLaTeX (no vntex needed)
├── images/en, images/vi         README pictures, per language
└── examples/
    ├── examples.py              code of every example, both languages (single source)
    ├── README.template.*.md     README skeletons; code blocks are written as {{example-name}}
    ├── render.py                builds the examples and crops them into images/<lang>/
    ├── build_readme.py          fills code from examples.py into README.md / README.vi.md
    └── readme-examples-*.tex    generated, do not edit
```

- **Changing the package:** edit `annotate-plus/annotate-plus.sty`, then copy it over the ones in `report-assignment/`, `report-thesis/`, `slides/`. All four copies must be identical.
- **Building the demos:** `cd annotate-plus && latexmk demo.tex` (or `demo-beamer.tex`).
- **Changing an example or the README text:** edit `examples/examples.py` or `examples/README.template.*.md`, then run `python3 examples/render.py` (needs `xelatex`, `pdftoppm`, Pillow) and `python3 examples/build_readme.py`. Do not edit `README.md` / `README.vi.md` directly.

---

## 12. Credits and license

MIT. Full text at the end of `annotate-plus.sty`.

| Part | Source |
|---|---|
| `\eqnmark`, `\eqnmarkbox`, `\annotate`, `\annotatetwo` | [`annotate-equations`](https://github.com/st--/annotate-equations) v0.2.2, © 2022 ST John, MIT. Embedded verbatim |
| Layouts behind `\annotatebrace`, `\annotateat`, `\eqnmarkboxdark` | [`annotated_latex_equations`](https://github.com/synercys/annotated_latex_equations), © Sibin Mohan, MIT. Reimplemented as commands |
| `\annotatecurve`, `\annotategroup`, `\eqnterm`, `\eqnmarkrel`, the palette, wrapping and side switching | New in `annotate-plus` |
