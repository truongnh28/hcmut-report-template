# Nguồn duy nhất cho ví dụ trong README / single source for README examples.
# Mỗi mục vừa là code hiển thị trong README, vừa là code render ảnh (images/<lang>/<name>.png).
EXAMPLES = {
 "vi": {
"ex01-quickstart": r"""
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
""",
"ex02-mark-styles": r"""
\begin{equation*}
  \eqnmark[apBlue]{a}{\alpha} + \eqnmarkbox[apGreen]{b}{\beta}
  + \eqnmarkboxdark[apOrange]{c}{\gamma}
\end{equation*}
\annotate[yshift=1em]{above,left}{a}{\texttt{\textbackslash eqnmark}: chỉ tô chữ}
\annotate[yshift=-1em]{below,left}{b}{\texttt{\textbackslash eqnmarkbox}: nền nhạt}
\annotate[yshift=1em]{above,right}{c}{\texttt{\textbackslash eqnmarkboxdark}: nền đậm}
""",
"ex03-annotate": r"""
\begin{equation*}
  \eqnmark[apVermilion]{x1}{x} + 2\,\eqnmark[apVermilion]{x2}{x}
  = \eqnmarkbox[apBlue]{y}{y}
\end{equation*}
\annotate[yshift=1em]{above,right}{x1,x2}{cùng một biến}
\annotate[yshift=-1em]{below,left,label below}{y}{kết quả\\(nhãn hai dòng)}
""",
"ex04-annotatetwo": r"""
\begin{equation*}
  \Pr[\mathcal{R}(\eqnmarkbox[apVermilion]{t1}{\tau_i}) \in \mathcal{S}]
  \leq e^{\epsilon}\,
  \Pr[\mathcal{R}(\eqnmarkbox[apVermilion]{t2}{\tau_i'}) \in \mathcal{S}]
\end{equation*}
\annotatetwo[yshift=1.2em]{above}{t1}{t2}{hai task lân cận}
""",
"ex05-brace": r"""
\begin{equation*}
  \mathrm{Attention}(Q,K,V) =
  \eqnmark[apBlue]{sm}{\mathrm{softmax}}
  \biggl( \frac{Q K^{\top}}{\sqrt{d_k}} \eqnmark[apBlue]{rp}{\biggr)}
  \eqnmarkbox[apPurple]{v}{V}
\end{equation*}
\annotatebrace{below}{sm}{rp}{ma trận trọng số\\(mỗi hàng cộng lại bằng 1)}
\annotate[yshift=1em]{above,right}{v}{values}
""",
"ex06-annotateat": r"""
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
""",
"ex07-curve": r"""
\begin{equation*}
  \mathcal{L} = \eqnmarkbox[apGreen]{ce}{-\textstyle\sum_i y_i \log \hat{y}_i}
              + \eqnmarkbox[apOrange]{reg}{\lambda \lVert w \rVert^2}
\end{equation*}
\annotatecurve{reg}{north}{1.9cm,0.9cm}{regularization}
\annotatecurve[bend left=30]{ce}{south}{-2.0cm,-0.8cm}{cross-entropy}
""",
"ex08-group-term": r"""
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
""",
"ex09-rel": r"""
\begin{equation*}
  a \eqnmark[apVermilion]{bad}{=} b
  \qquad\qquad
  a \eqnmarkrel[apGreen]{good}{=} b
\end{equation*}
\annotate[yshift=-1em]{below,left}{bad}{\texttt{\textbackslash eqnmark}: sai khoảng cách}
\annotate[yshift=-1em]{below,right}{good}{\texttt{\textbackslash eqnmarkrel}: đúng khoảng cách}
""",
"ex10-wrap": r"""
\begin{equation*}
  \eqnmarkbox[apBlue]{ldoc}{\mathcal{L}_{doc} = \mathrm{InfoNCE}(\mathbf{d}, \mathbf{t}_{tgt})},
  \qquad
  \eqnmarkbox[apOrange]{lsrc}{\mathcal{L}_{src} = \mathrm{InfoNCE}(\mathbf{s}, \mathbf{t}_{src})}
\end{equation*}
\annotate[yshift=1em]{above,left}{ldoc}{căn chỉnh sản phẩm đích (bật ở mọi biến thể có Align)}
\annotate[yshift=-1em]{below,right}{lsrc}{căn chỉnh sản phẩm nguồn (chỉ có ở biến thể hai lượt)}
""",
 },
 "en": {
"ex01-quickstart": r"""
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
""",
"ex02-mark-styles": r"""
\begin{equation*}
  \eqnmark[apBlue]{a}{\alpha} + \eqnmarkbox[apGreen]{b}{\beta}
  + \eqnmarkboxdark[apOrange]{c}{\gamma}
\end{equation*}
\annotate[yshift=1em]{above,left}{a}{\texttt{\textbackslash eqnmark}: colored text}
\annotate[yshift=-1em]{below,left}{b}{\texttt{\textbackslash eqnmarkbox}: light background}
\annotate[yshift=1em]{above,right}{c}{\texttt{\textbackslash eqnmarkboxdark}: dark background}
""",
"ex03-annotate": r"""
\begin{equation*}
  \eqnmark[apVermilion]{x1}{x} + 2\,\eqnmark[apVermilion]{x2}{x}
  = \eqnmarkbox[apBlue]{y}{y}
\end{equation*}
\annotate[yshift=1em]{above,right}{x1,x2}{same variable}
\annotate[yshift=-1em]{below,left,label below}{y}{result\\(two-line label)}
""",
"ex04-annotatetwo": r"""
\begin{equation*}
  \Pr[\mathcal{R}(\eqnmarkbox[apVermilion]{t1}{\tau_i}) \in \mathcal{S}]
  \leq e^{\epsilon}\,
  \Pr[\mathcal{R}(\eqnmarkbox[apVermilion]{t2}{\tau_i'}) \in \mathcal{S}]
\end{equation*}
\annotatetwo[yshift=1.2em]{above}{t1}{t2}{neighboring tasks}
""",
"ex05-brace": r"""
\begin{equation*}
  \mathrm{Attention}(Q,K,V) =
  \eqnmark[apBlue]{sm}{\mathrm{softmax}}
  \biggl( \frac{Q K^{\top}}{\sqrt{d_k}} \eqnmark[apBlue]{rp}{\biggr)}
  \eqnmarkbox[apPurple]{v}{V}
\end{equation*}
\annotatebrace{below}{sm}{rp}{weight matrix\\(each row sums to 1)}
\annotate[yshift=1em]{above,right}{v}{values}
""",
"ex06-annotateat": r"""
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
""",
"ex07-curve": r"""
\begin{equation*}
  \mathcal{L} = \eqnmarkbox[apGreen]{ce}{-\textstyle\sum_i y_i \log \hat{y}_i}
              + \eqnmarkbox[apOrange]{reg}{\lambda \lVert w \rVert^2}
\end{equation*}
\annotatecurve{reg}{north}{1.9cm,0.9cm}{regularization}
\annotatecurve[bend left=30]{ce}{south}{-2.0cm,-0.8cm}{cross-entropy}
""",
"ex08-group-term": r"""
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
""",
"ex09-rel": r"""
\begin{equation*}
  a \eqnmark[apVermilion]{bad}{=} b
  \qquad\qquad
  a \eqnmarkrel[apGreen]{good}{=} b
\end{equation*}
\annotate[yshift=-1em]{below,left}{bad}{\texttt{\textbackslash eqnmark}: wrong spacing}
\annotate[yshift=-1em]{below,right}{good}{\texttt{\textbackslash eqnmarkrel}: correct spacing}
""",
"ex10-wrap": r"""
\begin{equation*}
  \eqnmarkbox[apBlue]{ldoc}{\mathcal{L}_{doc} = \mathrm{InfoNCE}(\mathbf{d}, \mathbf{t}_{tgt})},
  \qquad
  \eqnmarkbox[apOrange]{lsrc}{\mathcal{L}_{src} = \mathrm{InfoNCE}(\mathbf{s}, \mathbf{t}_{src})}
\end{equation*}
\annotate[yshift=1em]{above,left}{ldoc}{aligns the target product (on in every Align variant)}
\annotate[yshift=-1em]{below,right}{lsrc}{aligns the source product (two-pass variants only)}
""",
 },
}

PALETTE = ['apBlue', 'apOrange', 'apGreen', 'apVermilion', 'apPurple', 'apSky', 'apYellow']
