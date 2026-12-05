# annotate-plus — tô màu và chú thích từng phần công thức

[English](README.md) | **Tiếng Việt**

`annotate-plus` tô màu từng thành phần (term) trong công thức LaTeX, rồi gắn nhãn, mũi tên, ngoặc hoặc khung vào đúng thành phần đó. Màu của nhãn tự khớp với màu của term.

![Ví dụ: công thức Bayes với bốn nhãn](images/vi/ex01-quickstart.png)

Package là **một file duy nhất** (`annotate-plus.sty`). File này nhúng sẵn [`annotate-equations`](https://github.com/st--/annotate-equations) v0.2.2 của ST John, và thêm các kiểu bố cục lấy từ [`annotated_latex_equations`](https://github.com/synercys/annotated_latex_equations) của Sibin Mohan dưới dạng lệnh dùng lại được. Chỉ cần TikZ, xcolor và tikzpagenodes, đều có trong TeX Live, MiKTeX và Overleaf.

## Mục lục

1. [Bắt đầu nhanh](#1-bắt-đầu-nhanh)
2. [Cách hoạt động](#2-cách-hoạt-động)
3. [Đánh dấu term](#3-đánh-dấu-term)
4. [Gắn chú thích](#4-gắn-chú-thích)
5. [Màu](#5-màu)
6. [Tùy biến giao diện](#6-tùy-biến-giao-diện)
7. [Dùng trong từng template và Overleaf](#7-dùng-trong-từng-template-và-overleaf)
8. [Mẹo bố cục](#8-mẹo-bố-cục)
9. [Xử lý lỗi](#9-xử-lý-lỗi)
10. [Bảng tra nhanh](#10-bảng-tra-nhanh)
11. [Cấu trúc thư mục và cập nhật package](#11-cấu-trúc-thư-mục-và-cập-nhật-package)
12. [Nguồn và giấy phép](#12-nguồn-và-giấy-phép)

---

## 1. Bắt đầu nhanh

### Cài đặt

| Bạn đang dùng | Việc cần làm |
|---|---|
| Một template trong repo này (`report-assignment/`, `report-thesis/`, `slides/`) | Không cần làm gì. File `.sty` đã nằm trong thư mục và preamble đã có `\usepackage{annotate-plus}` |
| Project LaTeX khác | Copy `annotate-plus.sty` vào cạnh file `.tex` chính, thêm `\usepackage{annotate-plus}` vào preamble |
| Overleaf | Upload `annotate-plus.sty` vào cùng thư mục với file chính, thêm `\usepackage{annotate-plus}` |

Engine: pdfLaTeX, XeLaTeX, LuaLaTeX. Class: `article`, `book`, `report`, `beamer`.

### Ba bước

1. **Đánh dấu term** trong công thức bằng `\eqnmark` hoặc `\eqnmarkbox`, đặt cho mỗi term một tên node.
2. **Gọi lệnh chú thích** (`\annotate`, `\annotatebrace`, ...) *ngay sau* `\end{equation}`, trỏ tới tên node.
3. **Chừa chỗ** bằng `\vspace` phía trên và phía dưới, rồi **compile 2 lần**. `latexmk` tự compile đủ số lần cần thiết.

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

Kết quả là hình ở đầu trang.

---

## 2. Cách hoạt động

- `\eqnmark[màu]{tên}{term}` tô màu term và đặt một **node TikZ** tên `tên` lên vị trí của nó. Màu cũng được ghi lại theo tên node.
- Các lệnh `\annotate…` vẽ nhãn và mũi tên trên một lớp **overlay**, nối tới node theo tên. Nhãn, mũi tên và ngoặc tự lấy màu đã ghi của node.
- Vị trí của node chỉ biết được sau lần compile đầu, khi nó được ghi vào file `.aux`. Vì vậy:
  - **Lần 1**: nhãn có thể nằm lệch hoặc dồn về góc trang.
  - **Lần 2**: nhãn vào đúng chỗ.
- Overlay **không chiếm chỗ** trên trang: nhãn có thể đè lên chữ xung quanh nếu không chừa khoảng bằng `\vspace`.

---

## 3. Đánh dấu term

| Lệnh | Hiển thị | Dùng khi |
|---|---|---|
| `\eqnmark[màu]{tên}{term}` | Chữ màu, không nền | Term ngắn, hoặc nhiều term cạnh nhau |
| `\eqnmarkbox[màu]{tên}{term}` | Nền màu nhạt | Term chính cần nổi bật |
| `\eqnmarkboxdark[màu]{tên}{term}` | Nền màu đậm | Một term quan trọng nhất trong công thức |
| `\eqnmarkrel[màu]{tên}{=}` | Chữ màu, giữ khoảng cách của quan hệ | `=`, `\leq`, `\approx`, `\in`, ... |
| `\eqnmarkboxrel[màu]{tên}{=}` | Nền nhạt, giữ khoảng cách của quan hệ | Như trên, có nền |

Tham số:

| Tham số | Bắt buộc | Ý nghĩa |
|---|---|---|
| `[màu]` | Không | Tên màu xcolor (`apBlue`, `red`, `NavyBlue!80`, ...). Bỏ trống thì dùng màu chữ hiện tại |
| `{tên}` | Có | Tên node, **duy nhất trong cả tài liệu**. Chỉ dùng chữ, số, `-`, `_` |
| `{term}` | Có | Nội dung toán học. Cỡ chữ tự đúng trong display, inline, chỉ số trên và chỉ số dưới |

```latex
\begin{equation*}
  \eqnmark[apBlue]{a}{\alpha} + \eqnmarkbox[apGreen]{b}{\beta}
  + \eqnmarkboxdark[apOrange]{c}{\gamma}
\end{equation*}
\annotate[yshift=1em]{above,left}{a}{\texttt{\textbackslash eqnmark}: chỉ tô chữ}
\annotate[yshift=-1em]{below,left}{b}{\texttt{\textbackslash eqnmarkbox}: nền nhạt}
\annotate[yshift=1em]{above,right}{c}{\texttt{\textbackslash eqnmarkboxdark}: nền đậm}
```

![Ba kiểu đánh dấu](images/vi/ex02-mark-styles.png)

**Quan hệ (`=`, `\leq`, ...) phải dùng `\eqnmarkrel`.** Nếu dùng `\eqnmark`, TeX mất thông tin "đây là quan hệ" nên khoảng cách hai bên bị sai:

```latex
\begin{equation*}
  a \eqnmark[apVermilion]{bad}{=} b
  \qquad\qquad
  a \eqnmarkrel[apGreen]{good}{=} b
\end{equation*}
\annotate[yshift=-1em]{below,left}{bad}{\texttt{\textbackslash eqnmark}: sai khoảng cách}
\annotate[yshift=-1em]{below,right}{good}{\texttt{\textbackslash eqnmarkrel}: đúng khoảng cách}
```

![So sánh eqnmark và eqnmarkrel](images/vi/ex09-rel.png)

---

## 4. Gắn chú thích

Mọi lệnh chú thích đặt **sau** `\end{equation}` (hoặc `\]`, `\end{align}`, ...), không đặt bên trong môi trường công thức.

### 4.1 `\annotate` — nhãn có mũi tên gấp khúc

```
\annotate[tùy chọn TikZ]{vị trí}{node1[,node2,...]}{nhãn}
```

| Tham số | Giá trị | Ý nghĩa |
|---|---|---|
| `[tùy chọn TikZ]` | `yshift=1em`, `xshift=-2em`, `text width=3cm`, ... | Truyền thẳng vào node nhãn. `yshift` là cách chỉnh khoảng cách tới công thức |
| `{vị trí}` | `above` / `below` | Nhãn nằm trên / dưới công thức |
| | `left` / `right` | Nhãn mọc sang trái / phải của term |
| | `label above` / `label below` | Mũi tên chạm cạnh dưới / cạnh trên của nhãn. Dùng `label below` cho nhãn nhiều dòng phía dưới |
| `{node1,node2,...}` | Một hoặc nhiều tên node | Nhiều node thì mỗi node có một mũi tên, cùng trỏ về một nhãn. Màu lấy theo node đầu |
| `{nhãn}` | Text, có thể chứa `$...$` | Xuống dòng bằng `\\` |

```latex
\begin{equation*}
  \eqnmark[apVermilion]{x1}{x} + 2\,\eqnmark[apVermilion]{x2}{x}
  = \eqnmarkbox[apBlue]{y}{y}
\end{equation*}
\annotate[yshift=1em]{above,right}{x1,x2}{cùng một biến}
\annotate[yshift=-1em]{below,left,label below}{y}{kết quả\\(nhãn hai dòng)}
```

![annotate với nhiều node và nhãn hai dòng](images/vi/ex03-annotate.png)

### 4.2 `\annotatetwo` — một nhãn nối hai lần xuất hiện

```
\annotatetwo[tùy chọn TikZ]{above|below}{node1}{node2}{nhãn}
```

Nhãn nằm giữa hai node, mũi tên hai đầu. Dùng cho cùng một biến xuất hiện ở hai vế.

```latex
\begin{equation*}
  \Pr[\mathcal{R}(\eqnmarkbox[apVermilion]{t1}{\tau_i}) \in \mathcal{S}]
  \leq e^{\epsilon}\,
  \Pr[\mathcal{R}(\eqnmarkbox[apVermilion]{t2}{\tau_i'}) \in \mathcal{S}]
\end{equation*}
\annotatetwo[yshift=1.2em]{above}{t1}{t2}{hai task lân cận}
```

![annotatetwo](images/vi/ex04-annotatetwo.png)

### 4.3 `\annotatebrace` — ngoặc nhọn cho một cụm term

```
\annotatebrace[tùy chọn TikZ cho nhãn]{above|below}{node đầu}{node cuối}{nhãn}
```

- Ngoặc trải từ cạnh trái của `node đầu` tới cạnh phải của `node cuối`. Độ cao lấy theo node cao hơn trong hai node.
- Màu lấy theo `node đầu`. Nhãn nhiều dòng dùng `\\`.
- Khi cụm có phần cao (phân số, ngoặc lớn), hãy **đánh dấu cả dấu đóng ngoặc** làm `node cuối`, như `\eqnmark[...]{rp}{\biggr)}`, để ngoặc không chồng lên phần đó.

```latex
\begin{equation*}
  \mathrm{Attention}(Q,K,V) =
  \eqnmark[apBlue]{sm}{\mathrm{softmax}}
  \biggl( \frac{Q K^{\top}}{\sqrt{d_k}} \eqnmark[apBlue]{rp}{\biggr)}
  \eqnmarkbox[apPurple]{v}{V}
\end{equation*}
\annotatebrace{below}{sm}{rp}{ma trận trọng số\\(mỗi hàng cộng lại bằng 1)}
\annotate[yshift=1em]{above,right}{v}{values}
```

![annotatebrace](images/vi/ex05-brace.png)

### 4.4 `\annotateat` — nhãn đặt tự do, tránh chồng chéo

```
\annotateat[tùy chọn TikZ cho nhãn]{node}{anchor}{dx,dy}{nhãn}
```

| Tham số | Ý nghĩa |
|---|---|
| `{anchor}` | Điểm trên term mà mũi tên chạm vào: `north`, `south`, `east`, `west`, `north east`, ... |
| `{dx,dy}` | Vị trí tâm nhãn so với anchor, ví dụ `{-2.2cm,1.6em}`. `dx` âm thì nhãn nằm bên trái |

Mũi tên gấp khúc tự nối tới cạnh gần nhất của nhãn. Dùng lệnh này khi công thức có nhiều term sát nhau và `\annotate` làm các nhãn đè lên nhau.

```latex
\begin{equation*}
  X_i = \frac{1}{\sum_{i=1}^{\eqnmarkbox[apPurple]{n}{N}}
                 \sum_{j=1}^{\eqnmarkbox[apBlue]{mi}{M_i}}
                 \tfrac{\eqnmarkbox[apVermilion]{lij}{l_i^j}}
                       {\eqnmarkbox[apGreen]{lmax}{l^{\max}}}}
\end{equation*}
\annotateat{n}{north}{-2.2cm,1.6em}{số đối tượng}
\annotateat{mi}{north}{2.6cm,2.4em}{số đối tượng khác}
\annotateat{lij}{north}{2.4cm,1.0em}{kích thước service thứ $j$}
\annotateat{lmax}{south}{-2.6cm,-1.6em}{kích thước tối đa}
```

![annotateat](images/vi/ex06-annotateat.png)

### 4.5 `\annotatecurve` — mũi tên cong

```
\annotatecurve[kiểu cong]{node}{anchor}{dx,dy}{nhãn}
```

Tham số giống `\annotateat`. `[kiểu cong]` mặc định là `bend left=30`; có thể truyền `bend right=40`, `out=90,in=0`, ... Nếu đường cong vòng ra phía xấu, đổi `left` thành `right`.

```latex
\begin{equation*}
  \mathcal{L} = \eqnmarkbox[apGreen]{ce}{-\textstyle\sum_i y_i \log \hat{y}_i}
              + \eqnmarkbox[apOrange]{reg}{\lambda \lVert w \rVert^2}
\end{equation*}
\annotatecurve{reg}{north}{1.9cm,0.9cm}{regularization}
\annotatecurve[bend left=30]{ce}{south}{-2.0cm,-0.8cm}{cross-entropy}
```

![annotatecurve](images/vi/ex07-curve.png)

### 4.6 `\annotategroup` và `\eqnterm` — khung nhóm, văn bản cùng màu

```
\annotategroup[màu]{node1,node2,...}{above|below|left|right}{nhãn}
\eqnterm{node}{văn bản}
```

- `\annotategroup` vẽ khung nét đứt bao các node, nhãn đặt sát khung. Màu mặc định là `gray`, nên truyền màu thì nhãn mới khớp với term.
- `\eqnterm` tô một đoạn văn bằng đúng màu của node, để người đọc nối câu giải thích với term trong công thức.

```latex
\begin{equation*}
  \eqnmarkbox[apBlue]{Xk}{X_k}
  = \eqnmark[apVermilion]{sum}{\sum_{n=0}^{N-1}}
    \eqnmarkbox[apGreen]{xn}{x_n}\;\;
    \eqnmark[apPurple]{e}{e^{-i 2\pi}}
    \eqnmarkboxdark[apOrange]{k}{k}\,
    \eqnmark[apPurple]{nN}{\tfrac{n}{N}}
\end{equation*}
\annotategroup[apPurple]{e,k,nN}{above}{quay quanh vòng tròn}

Để tìm \eqnterm{Xk}{năng lượng tại tần số $k$},
\eqnterm{e}{quay tín hiệu quanh vòng tròn} với \eqnterm{k}{tốc độ $k$},
rồi \eqnterm{sum}{lấy trung bình} các \eqnterm{xn}{điểm mẫu}.
```

![annotategroup và eqnterm](images/vi/ex08-group-term.png)

### 4.7 Nhãn dài: tự xuống dòng, không tràn lề

Mọi lệnh chú thích giữ nhãn trong vùng chữ của trang. Không cần thêm tham số nào:

- Nhãn vừa chỗ thì giữ một dòng như cũ.
- Nhãn dài hơn khoảng trống từ term tới lề thì tự xuống dòng trong khoảng trống đó.
- Với `\annotate`: nếu phía được chọn (`left`/`right`) hẹp hơn `\apwrapminwidth` (mặc định `3cm`) và phía kia rộng hơn, nhãn tự chuyển sang phía kia.
- Muốn tự ngắt dòng ở chỗ cụ thể thì vẫn dùng `\\`.

```latex
\begin{equation*}
  \eqnmarkbox[apBlue]{ldoc}{\mathcal{L}_{doc} = \mathrm{InfoNCE}(\mathbf{d}, \mathbf{t}_{tgt})},
  \qquad
  \eqnmarkbox[apOrange]{lsrc}{\mathcal{L}_{src} = \mathrm{InfoNCE}(\mathbf{s}, \mathbf{t}_{src})}
\end{equation*}
\annotate[yshift=1em]{above,left}{ldoc}{căn chỉnh sản phẩm đích (bật ở mọi biến thể có Align)}
\annotate[yshift=-1em]{below,right}{lsrc}{căn chỉnh sản phẩm nguồn (chỉ có ở biến thể hai lượt)}
```

![Nhãn dài tự xuống dòng; nét đứt là lề vùng chữ](images/vi/ex10-wrap.png)

Nét đứt trong hình là lề trái và lề phải của vùng chữ (chỉ vẽ để minh họa).

### 4.8 Chọn lệnh nào

| Tình huống | Lệnh |
|---|---|
| Giải thích một term | `\annotate` |
| Cùng một biến ở hai vị trí | `\annotatetwo`, hoặc `\annotate` với danh sách node |
| Giải thích ý nghĩa của cả một cụm | `\annotatebrace` |
| Công thức đông term, nhãn bị đè | `\annotateat` |
| Nhãn phải đặt xa, đường gấp khúc cắt qua công thức | `\annotatecurve` |
| Nhiều term cùng thuộc một khái niệm | `\annotategroup` |
| Đoạn văn giải thích ngay dưới công thức | `\eqnterm` |

---

## 5. Màu

Bảng màu Okabe–Ito có sẵn: người mù màu vẫn phân biệt được, và các màu vẫn khác nhau khi in đen trắng.

![Bảng màu](images/vi/palette.png)

- Dùng được mọi màu xcolor: `red`, `blue!70`, `NavyBlue` (cần `\usepackage[dvipsnames]{xcolor}` trước `annotate-plus`), ...
- Gán **màu theo ý nghĩa** để cả tài liệu nhất quán. Một khái niệm nên giữ một màu xuyên suốt:

```latex
\colorlet{cLoss}{apGreen}
\colorlet{cReg}{apOrange}
...
\eqnmarkbox[cLoss]{ce}{...}
```

---

## 6. Tùy biến giao diện

Đặt trong preamble, sau `\usepackage{annotate-plus}`. Áp dụng cho cả tài liệu.

| Muốn đổi | Lệnh |
|---|---|
| Font và cỡ chữ nhãn | `\renewcommand{\eqnannotationfont}{\sffamily\scriptsize}` |
| Độ đậm của nền `\eqnmarkbox` (mặc định 17) | `\renewcommand{\eqnhighlightshade}{25}` |
| Nền co theo chiều cao chữ (mặc định: mọi nền cao bằng nhau) | `\renewcommand{\eqnhighlightheight}{}` |
| Mũi tên của `\annotate`, `\annotatetwo`, `\annotateat`, `\annotatecurve` | `\tikzset{annotate equations/arrow/.style={thick}}` |
| Mũi tên riêng của `\annotateat`, `\annotatecurve` | `\tikzset{annotate plus/arrow/.style={->, >=latex, thick}}` |
| Text nhãn của `\annotatebrace`, `\annotateat`, `\annotatecurve`, `\annotategroup` | `\tikzset{annotate plus/text/.append style={font=\sffamily\scriptsize}}` |
| Ngoặc | `\tikzset{annotate plus/brace/.append style={decoration={amplitude=7pt}}}` |
| Khung nhóm | `\tikzset{annotate plus/group/.append style={solid, rounded corners=1pt}}` |
| Khoảng cách ngoặc ↔ công thức, ngoặc ↔ nhãn | `\renewcommand{\apbracegap}{5pt}`, `\renewcommand{\aplabelgap}{6pt}` |
| Tắt tự xuống dòng và tự đổi phía (cả tài liệu, hoặc trong một group `{...}`) | `\apwrapfalse` |
| Khoảng hở tối thiểu giữa nhãn và lề vùng chữ (mặc định `2pt`) | `\renewcommand{\apwrapmargin}{5pt}` |
| Ngưỡng để `\annotate` đổi phía (mặc định `3cm`) | `\renewcommand{\apwrapminwidth}{4cm}` |

Chỉnh riêng một nhãn thì truyền tùy chọn TikZ vào chính lệnh đó: `\annotate[yshift=2em, text width=4cm]{...}`.

---

## 7. Dùng trong từng template và Overleaf

### `report-thesis/`, `report-assignment/`

Dùng như ví dụ ở trên trong `equation`, `equation*`, `align`, `align*`. Với `align`, mọi lệnh chú thích đặt sau `\end{align}`.

### `slides/` (Beamer)

Bọc từng lệnh chú thích trong `\onslide<n->{...}` để nhãn hiện lần lượt từng bước. Công thức trên slide nên để cỡ `\Large` cho dễ đọc. Ví dụ đầy đủ ở `demo-beamer.tex`:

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
  \onslide<2->{\annotatetwo[yshift=1.2em]{above}{q}{kt}{độ tương đồng query–key}}
  \onslide<3->{\annotatecurve[bend left=25]{dk}{east}{2.9cm,-0.6cm}{chống softmax bão hòa\\khi $d_k$ lớn}}
  \onslide<4->{\annotatebrace{below}{sm}{rp}{trọng số attention}}
  \onslide<5->{\annotateat{v}{north}{1.4cm,1.4em}{values}}
\end{frame}
```

### Overleaf

Mỗi thư mục template đã có sẵn bản copy `annotate-plus.sty`. Upload cả thư mục là chạy. Overleaf tự compile nhiều lần, nên không cần thao tác gì thêm.

---

## 8. Mẹo bố cục

- **Chừa chỗ.** Khoảng `\vspace{2em}` cho mỗi tầng nhãn phía trên hoặc phía dưới công thức. Nhãn hai dòng cần khoảng `3em`.
- **So le trên/dưới.** Các term sát nhau thì xen kẽ `above` và `below`, `left` và `right`, để nhãn không đè lên nhau.
- **Ít nhãn mỗi công thức.** Quá nhiều nhãn làm công thức khó đọc. Khi đó tách thành hai công thức, hoặc dùng `\eqnterm` để giải thích trong đoạn văn.
- **Tên node theo công thức.** Thêm tiền tố cho tên, ví dụ `bayes-post`, `att-q`, để không trùng tên giữa các chương.
- **Chỉ số trên và dưới.** Box có padding nên làm giãn chữ trong chỉ số. Đặt padding về 0 ngay trong chỉ số:

  ```latex
  a_{\setlength{\fboxsep}{0pt}\eqnmark[apBlue]{idx}{i}}
  ```

- **Hai công thức cạnh nhau.** Đặt mỗi công thức trong một `minipage`, gồm cả `\vspace` và các lệnh chú thích của nó (xem mục 6 trong `demo.pdf`).
- **Trong `figure`.** Bọc công thức và chú thích trong `figure` thì cả khối di chuyển cùng nhau và có caption.

---

## 9. Xử lý lỗi

| Triệu chứng | Nguyên nhân | Cách sửa |
|---|---|---|
| Nhãn lệch hoặc dồn về góc trang | Mới compile 1 lần | Compile thêm một lần, hoặc dùng `latexmk` |
| `Package pgf Error: No shape named 'xxx' is known` | Tên node trong lệnh chú thích gõ sai, hoặc lệnh chú thích đặt trước công thức | Kiểm tra lại tên và đặt lệnh sau `\end{equation}` |
| Nhãn đè lên đoạn văn phía trên hoặc dưới | Overlay không chiếm chỗ | Thêm `\vspace{2em}` trước hoặc sau công thức |
| Nhãn vẫn tràn ra lề | Nhãn bị dịch bằng `xshift`, hoặc máy thiếu `tikzpagenodes` (log có cảnh báo `tikzpagenodes.sty not found`) | Bỏ `xshift`, hoặc cài `tikzpagenodes` |
| Nhãn bị ép thành cột hẹp nhiều dòng | Term nằm sát lề và cả hai phía đều hẹp | Dùng `\annotateat` để đặt nhãn ở chỗ rộng hơn, hoặc rút ngắn nhãn |
| Hai nhãn đè lên nhau | Hai term sát nhau, cùng hướng | Đổi `left`/`right`, `above`/`below`, tăng `yshift`, hoặc dùng `\annotateat` |
| Khoảng cách quanh `=`, `\leq` sai | Dùng `\eqnmark` cho quan hệ | Dùng `\eqnmarkrel` / `\eqnmarkboxrel` |
| Chỉ số bị giãn rộng | Padding của box | `\setlength{\fboxsep}{0pt}` trong chỉ số (mục 8) |
| Ngoặc của `\annotatebrace` chồng lên phân số | Ngoặc tính độ cao theo node đầu và node cuối | Đánh dấu dấu đóng ngoặc lớn làm `node cuối` |
| Nhãn hoặc mũi tên màu đen | Node tạo bằng `\tikzmarknode` thay vì `\eqnmark*`, nên không có màu ghi lại | Dùng `\eqnmark` / `\eqnmarkbox` |
| `File 'annotate-plus.sty' not found` | Thiếu file cạnh `.tex` chính (thường gặp trên Overleaf) | Copy `annotate-plus.sty` vào cùng thư mục |
| Đã load thêm `\usepackage{annotate-equations}` | — | Không lỗi: `annotate-plus` tự nhường cho bản đã load trước, hoặc làm bản load sau thành no-op |

---

## 10. Bảng tra nhanh

| Lệnh | Cú pháp |
|---|---|
| Đánh dấu, chữ màu | `\eqnmark[màu]{tên}{term}` |
| Đánh dấu, nền nhạt | `\eqnmarkbox[màu]{tên}{term}` |
| Đánh dấu, nền đậm | `\eqnmarkboxdark[màu]{tên}{term}` |
| Đánh dấu quan hệ | `\eqnmarkrel[màu]{tên}{=}` / `\eqnmarkboxrel[màu]{tên}{=}` |
| Nhãn | `\annotate[opts]{above\|below,left\|right[,label below]}{tên[,tên2]}{nhãn}` |
| Nhãn nối hai node | `\annotatetwo[opts]{above\|below}{tên1}{tên2}{nhãn}` |
| Ngoặc | `\annotatebrace[opts]{above\|below}{tên đầu}{tên cuối}{nhãn}` |
| Nhãn tự do | `\annotateat[opts]{tên}{anchor}{dx,dy}{nhãn}` |
| Mũi tên cong | `\annotatecurve[bend]{tên}{anchor}{dx,dy}{nhãn}` |
| Khung nhóm | `\annotategroup[màu]{tên1,tên2,...}{above\|below\|left\|right}{nhãn}` |
| Văn bản cùng màu | `\eqnterm{tên}{văn bản}` |
| Tắt tự xuống dòng | `\apwrapfalse` |
| Màu có sẵn | `apBlue`, `apOrange`, `apGreen`, `apVermilion`, `apPurple`, `apSky`, `apYellow` |

---

## 11. Cấu trúc thư mục và cập nhật package

```
annotate-plus/
├── annotate-plus.sty            bản gốc của package
├── README.md / README.vi.md     hướng dẫn (English / Tiếng Việt)
├── demo.tex / demo.pdf          mọi lệnh, ghi rõ ý tưởng lấy từ repo nào
├── demo-beamer.tex / .pdf       chú thích hiện từng bước bằng \onslide
├── .latexmkrc                   build demo bằng XeLaTeX (không cần vntex)
├── images/en, images/vi         ảnh minh họa trong README, theo ngôn ngữ
└── examples/
    ├── examples.py              code của mọi ví dụ, cả hai ngôn ngữ (nguồn duy nhất)
    ├── README.template.*.md     khung README, khối code ghi dạng {{tên-ví-dụ}}
    ├── render.py                build ví dụ và cắt ảnh vào images/<lang>/
    ├── build_readme.py          điền code từ examples.py vào README.md / README.vi.md
    └── readme-examples-*.tex    file sinh tự động, không sửa tay
```

- **Sửa package:** sửa `annotate-plus/annotate-plus.sty`, rồi copy đè vào `report-assignment/`, `report-thesis/`, `slides/`. Bốn bản copy phải giống hệt nhau.
- **Build demo:** `cd annotate-plus && latexmk demo.tex` (hoặc `demo-beamer.tex`).
- **Sửa ví dụ hoặc nội dung README:** sửa `examples/examples.py` hoặc `examples/README.template.*.md`, rồi chạy `python3 examples/render.py` (cần `xelatex`, `pdftoppm`, Pillow) và `python3 examples/build_readme.py`. Không sửa trực tiếp `README.md` / `README.vi.md`.

---

## 12. Nguồn và giấy phép

MIT. Toàn văn ở cuối `annotate-plus.sty`.

| Phần | Nguồn |
|---|---|
| `\eqnmark`, `\eqnmarkbox`, `\annotate`, `\annotatetwo` | [`annotate-equations`](https://github.com/st--/annotate-equations) v0.2.2, © 2022 ST John, MIT. Nhúng nguyên văn |
| Kiểu bố cục của `\annotatebrace`, `\annotateat`, `\eqnmarkboxdark` | [`annotated_latex_equations`](https://github.com/synercys/annotated_latex_equations), © Sibin Mohan, MIT. Viết lại thành lệnh |
| `\annotatecurve`, `\annotategroup`, `\eqnterm`, `\eqnmarkrel`, bảng màu, tự xuống dòng / tự đổi phía | Mới trong `annotate-plus` |
