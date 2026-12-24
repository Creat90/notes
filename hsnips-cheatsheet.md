# HyperSnips markdown.hsnips 全片段对照表（192 条）

- 文件：`C:/Users/Create/AppData/Roaming/Code/User/globalStorage/draivin.hsnips/hsnips/markdown.hsnips`，共 192 个片段。
- 「触发」列是输入示例（plain 触发词原样输入；regex 片段给的是能触发的代表性输入）。
- 「输出」列是实际插入的 LaTeX 源码；`□` 表示 Tab 停靠位（按 Tab 依次跳转填写），不是要输入的字符。多行以 ⏎ 表示。
- 「渲染效果」列是默认输出在数学模式下的样子（`$…$` 内）；纯文本片段以代码显示。
- 标「非自动」的需在触发词后按 Tab 展开；其余为键入即展开（A/iA）。

## 1. 分式（Fraction Match）（3 条）

| 行 | 触发（输入示例） | 输出（插入源码，□ = Tab 位） | 渲染效果 | 备注 |
|---|---|---|---|---|
| 82 | `//` | `\frac{□}{□}` | $\frac{a}{b}$ | 在数学环境中输入；两个 Tab 位依次是分子、分母 |
| 87 | `x^2/` | `\frac{x^2}{□}` | $\frac{x^2}{y}$ | 不带括号：斜杠前紧跟的最后一项当分子（如 x^2/、2x/、x_1/），分母是 Tab 位 |
| 93 | `(a+b)/` | `\frac{(a+b)}{□}` | $\frac{(a+b)}{y}$ | 带括号：也支持 2(a+b)/、f(x)/、alpha(a+b)/、x+(a+b)/、(a+b)^2/ 等 |

## 2. 自动捕获帽号/上标修饰（Auto Capture Hat）（8 条）

| 行 | 触发（输入示例） | 输出（插入源码，□ = Tab 位） | 渲染效果 | 备注 |
|---|---|---|---|---|
| 101 | `xhbar（或 xBAR）` | `\overline{x}` | $\overline{x}$ | 后缀自动包裹：x 可为任意变量（x_1、alpha 等）；大小写后缀效果相同 |
| 106 | `xhtd（或 xTD）` | `\tilde{x}` | $\tilde{x}$ |  |
| 111 | `xbar` | `\bar{x}` | $\bar{x}$ |  |
| 116 | `xhat（或 xHAT）` | `\hat{x}` | $\hat{x}$ |  |
| 121 | `xhvec` | `\vec{x}` | $\vec{x}$ |  |
| 126 | `xrta` | `\overrightarrow{x}` | $\overrightarrow{x}$ |  |
| 131 | `xdot` | `\dot{x}` | $\dot{x}$ |  |
| 137 | `xhdd` | `\ddot{x}` | $\ddot{x}$ |  |

## 3. 静态帽号/根号（Static Hat）（3 条）

| 行 | 触发（输入示例） | 输出（插入源码，□ = Tab 位） | 渲染效果 | 备注 |
|---|---|---|---|---|
| 144 | `hbar` | `\overline{□}` | $\overline{x}$ | 手打 \hbar 命令本身不触发，仍是标准 ℏ |
| 149 | `hat` | `\hat{□}` | $\hat{x}$ |  |
| 154 | `hsq` | `\sqrt{□}` | $\sqrt{x}$ |  |

## 4. 上标（Superscript）（8 条）

| 行 | 触发（输入示例） | 输出（插入源码，□ = Tab 位） | 渲染效果 | 备注 |
|---|---|---|---|---|
| 161 | `invs` | `^{-1}` | $x^{-1}$ |  |
| 166 | `dig` | `^{\circ}` | $90^{\circ}$ |  |
| 172 | `TR` | `^{\mathsf{T}}` | $A^{\mathsf{T}}$ |  |
| 177 | `CL` | `^{c}` | $x^{c}$ |  |
| 182 | `R+` | `R_0^+` | $R_0^+$ |  |
| 187 | `pow` | `^{2}` | $x^{2}$ | 默认上标 2，可改 |
| 192 | `tp` | `^{2}` | $x^{2}$ |  |
| 197 | `sr` | `^{2}` | $x^{2}$ |  |

## 5. 下标（Subscript）（10 条）

| 行 | 触发（输入示例） | 输出（插入源码，□ = Tab 位） | 渲染效果 | 备注 |
|---|---|---|---|---|
| 204 | `td` | `_{□}` | $x_{1}$ |  |
| 209 | `sb` | `_{2}` | $x_{2}$ |  |
| 214 | `{x}11` | `{x}_1` | $x_{1}$ | 右花括号后连按两次同一数字：}11 变成 }_1 |
| 219 | `x2` | `x_2` | $x_{2}$ | 字母后直接跟数字 |
| 225 | `x_12` | `x_{12}` | $x_{12}$ | 字母_两位数字自动加花括号 |
| 231 | `xS2` | `x_{2□}` | $x_{2}$ | 光标停在 2 与右花括号之间，可继续输入后续位数 |
| 236 | `xaa` | `x_a` | $x_{a}$ | 字母后重复输同一个 a~z 字母 |
| 241 | `xSaa` | `x_{a□}` | $x_{a}$ | S + 同一小写字母重复两次 |
| 247 | `\alphaaa` | `\alpha_a` | $\alpha_{a}$ | 希腊字母命令后重复同一小写字母 |
| 252 | `\alphaSaa` | `\alpha_{a□}` | $\alpha_{a}$ | 希腊字母命令 + S + 重复字母 |

## 6. 静态字体/数集（Static）（15 条）

| 行 | 触发（输入示例） | 输出（插入源码，□ = Tab 位） | 渲染效果 | 备注 |
|---|---|---|---|---|
| 262 | `txt` | `\text{□}` | $\text{abc}$ |  |
| 267 | `tit` | `\textit{□}` | $\textit{abc}$ |  |
| 272 | `mcal` | `\mathcal{□}` | $\mathcal{A}$ | 非自动：输入后按 Tab 展开 |
| 277 | `mbb` | `\mathbb{□}` | $\mathbb{A}$ |  |
| 282 | `mbf` | `\mathbf{□}` | $\mathbf{x}$ |  |
| 287 | `mbm` | `\bm{□}` | $\bm{x}$ |  |
| 292 | `KK` | `^{\mathrm{K}}` | $x^{\mathrm{K}}$ |  |
| 297 | `TT` | `^{\mathrm{T}}` | $x^{\mathrm{T}}$ |  |
| 302 | `HH` | `^{\mathrm{H}}` | $x^{\mathrm{H}}$ |  |
| 307 | `RR` | `\mathbb{R}` | $\mathbb{R}$ |  |
| 312 | `NN` | `\mathbb{N}` | $\mathbb{N}$ |  |
| 317 | `ZZ` | `\mathbb{Z}` | $\mathbb{Z}$ | 文件里 ZZ 重复定义了两次（317、322 行），不影响使用 |
| 322 | `ZZ` | `\mathbb{Z}` | $\mathbb{Z}$ | 与第 317 行重复 |
| 327 | `QQ` | `\mathbb{Q}` | $\mathbb{Q}$ |  |
| 332 | `CC` | `\mathbb{C}` | $\mathbb{C}$ |  |

## 7. 动态字体修饰（Dynamic Operation）（11 条）

| 行 | 触发（输入示例） | 输出（插入源码，□ = Tab 位） | 渲染效果 | 备注 |
|---|---|---|---|---|
| 340 | `xbf` | `\mathbf{x}` | $\mathbf{x}$ | 也匹配 xBF；变量可为 x_1、\alpha 等 |
| 346 | `xbm` | `\bm{x}` | $\bm{x}$ | bm/BM 均可；需 bm 宏包 |
| 351 | `0bm` | `\bm{0}` | $\bm{0}$ |  |
| 356 | `1bm` | `\bm{1}` | $\bm{1}$ |  |
| 362 | `xbs` | `\boldsymbol{x}` | $\boldsymbol{x}$ |  |
| 368 | `xsf` | `\mathsf{x}` | $\mathsf{x}$ |  |
| 374 | `xfrak` | `\mathfrak{x}` | $\mathfrak{x}$ |  |
| 380 | `xcal` | `\mathcal{X}` | $\mathcal{X}$ | 捕获的字母自动转大写 |
| 386 | `xrm` | `\mathrm{x}` | $\mathrm{x}$ | 前不能是反斜杠 |
| 392 | `xopn` | `\operatorname{x}` | $\operatorname{x}$ |  |
| 398 | `xbb` | `\mathbb{x}` | $\mathbb{x}$ |  |

## 8. 自动符号（Auto Symbol）（23 条）

| 行 | 触发（输入示例） | 输出（插入源码，□ = Tab 位） | 渲染效果 | 备注 |
|---|---|---|---|---|
| 406 | `oo` | `\infty` | $\infty$ | 在单词里也触发（iAmm） |
| 411 | `...` | `\cdots` | $\cdots$ |  |
| 416 | `12..` | `_1, _2, \cdots, _n` | $a_1, a_2, \cdots, a_n$ | 多位数拆成逐位下标，自动补 \cdots 与末项 |
| 421 | `12,` | `_1, _2` | $a_1, a_2$ | 逗号后的多位数拆成下标列表 |
| 426 | `<>` | `\diamond ` | $\diamond$ |  |
| 435 | `a+...` | ` \cdots ` | $a+\cdots$ | 紧跟 + 或 - 后的 ... 变为 \cdots |
| 444 | `a,...` | ` \ldots ` | $a,\ldots$ | 紧跟逗号后的 ... 变为 \ldots |
| 449 | `**` | `\cdot ` | $\cdot$ |  |
| 454 | `+-` | `\pm ` | $\pm$ |  |
| 459 | `-+` | `\mp ` | $\mp$ |  |
| 464 | `odot` | `\odot ` | $\odot$ | 已带反斜杠不触发 |
| 470 | `xx` | `\times ` | $a\times b$ |  |
| 475 | `eps` | `\epsilon` | $\epsilon$ |  |
| 481 | `veps` | `\varepsilon` | $\varepsilon$ |  |
| 487 | `ell` | `\ell` | $\ell$ | 已带反斜杠不触发 |
| 493 | `log` | `\log` | $\log$ | 已带反斜杠不触发 |
| 498 | `bin` | `\binom{\square}{\square}` | $\binom{n}{k}$ |  |
| 503 | `oth` | `\text{otherwise}` | $\text{otherwise}$ |  |
| 508 | `star` | `^{*}` | $x^{*}$ |  |
| 513 | `int` | `\int / \iint / \iiint / \oint` | $\int$ | 家族：int、iint、iiint、oint 自动补反斜杠 |
| 518 | `sum` | `\sum / \min / \max / \argmin / \argmax / \sup / \inf` | $\sum$ | argmin、argmax 标准 LaTeX 未定义，需 \DeclareMathOperator*；KaTeX 也可能不认 |
| 523 | `sin` | `\sin / \cos / \tan / \arccot / \cot / \csc / \ln / \exp / \det / \perp / \arcsin / \arccos / \arctan / \arccsc / \arcsec / \ell / \nabla / \notin / \not` | $\sin$ | arccot、arccsc、arcsec 标准 LaTeX 未定义（需自行 \DeclareMathOperator），KaTeX 同样不认；其余可用 |
| 528 | `alpha` | `\mu / \alpha / \sigma / \rho / \beta / \Beta / \gamma / \delta / \pi / \zeta / \eta / \varepsilon / \theta / \iota / \kappa / \vartheta / \lambda / \nu / \tau / \upsilon / \varphi / \phi / \chi / \psi / \omega / \Gamma / \Delta / \Theta / \Lambda / \Xi / \Pi / \Sigma / \Upsilon / \Phi / \Psi / \Omega` | $\alpha$ | Beta 标准 LaTeX 未定义（需 \newcommand），KaTeX 可能不认；其余可用 |

## 9. 间距（Space Symbol）（1 条）

| 行 | 触发（输入示例） | 输出（插入源码，□ = Tab 位） | 渲染效果 | 备注 |
|---|---|---|---|---|
| 534 | `quad` | `\quad` | $\quad$ |  |

## 10. 逻辑/集合符号（Logic Symbol）（18 条）

| 行 | 触发（输入示例） | 输出（插入源码，□ = Tab 位） | 渲染效果 | 备注 |
|---|---|---|---|---|
| 542 | `empty` | `\emptyset` | $\emptyset$ | 已带反斜杠不触发 |
| 548 | `inn` | `\in ` | $\in$ |  |
| 554 | `\lnot（或手误 \ln ot）` | `\lnot ` | $\lnot$ | 触发式为 \ln ?ot，把 \ln ot 纠正为 \lnot |
| 559 | `sse` | `\subseteq ` | $\subseteq$ |  |
| 564 | `sqs` | `\sqsubseteq ` | $\sqsubseteq$ |  |
| 569 | `tto` | `\to ` | $\to$ |  |
| 575 | `ott` | `\leftarrow ` | $\leftarrow$ |  |
| 581 | `cap` | `\cap / \cup / \land / \lor / \lnot / \oplus / \ominus / \otimes / \sqcap / \sqcup / \vdash / \models` | $\cap$ | 已带反斜杠不触发 |
| 587 | `bot` | `\bot / \top / \dagger` | $\bot$ | 前须为词边界或数字；已带反斜杠不触发 |
| 592 | `->` | `\to ` | $\to$ |  |
| 597 | `!>` | `\mapsto ` | $\mapsto$ |  |
| 602 | `=>` | `\implies` | $\implies$ |  |
| 607 | `=<` | `\impliedby` | $\impliedby$ |  |
| 613 | `iff` | `\iff` | $\iff$ | 已带反斜杠不触发 |
| 618 | `EE` | `\exists ` | $\exists$ |  |
| 623 | `AA` | `\forall ` | $\forall$ | 已带反斜杠不触发 |
| 628 | `bec` | `\because ` | $\because$ |  |
| 633 | `thr` | `\therefore ` | $\therefore$ |  |

## 11. 概率统计符号（Possibility Symbol）（4 条）

| 行 | 触发（输入示例） | 输出（插入源码，□ = Tab 位） | 渲染效果 | 备注 |
|---|---|---|---|---|
| 641 | `Pr` | `\operatorname{Pr}` | $\operatorname{Pr}$ | 已带反斜杠不触发 |
| 646 | `Var` | `\operatorname{Var}` | $\operatorname{Var}$ |  |
| 651 | `Cov` | `\operatorname{Cov}` | $\operatorname{Cov}$ |  |
| 656 | `Exp` | `\mathbb{E}` | $\mathbb{E}$ |  |

## 12. 比较符号（Compare Symbol）（12 条）

| 行 | 触发（输入示例） | 输出（插入源码，□ = Tab 位） | 渲染效果 | 备注 |
|---|---|---|---|---|
| 664 | `--` | `\setminus` | $\setminus$ |  |
| 669 | `>=` | `\ge ` | $\ge$ |  |
| 674 | `dis` | `\displaystyle ` | $\displaystyle$ |  |
| 679 | `<=` | `\le ` | $\le$ |  |
| 684 | `!=` | `\neq ` | $\neq$ |  |
| 689 | `==` | `\equiv ` | $\equiv$ |  |
| 694 | `sim` | `\sim ` | $\sim$ | 已带反斜杠不触发 |
| 699 | `\sim eq` | `\simeq ` | $\simeq$ |  |
| 704 | `~~` | `\approx ` | $\approx$ |  |
| 709 | `~=` | `\cong` | $\cong$ |  |
| 714 | `>>` | `\gg` | $\gg$ |  |
| 720 | `<<` | `\ll` | $\ll$ |  |

## 13. 自动数学模式（Auto Math Mode）（4 条）

| 行 | 触发（输入示例） | 输出（插入源码，□ = Tab 位） | 渲染效果 | 备注 |
|---|---|---|---|---|
| 729 | `lm` | `$□$` | `$\square$` | wA：词边界处自动展开为行内数学 $…$；文本类 |
| 733 | `dm` | `$$⏎□⏎$$` | `$$⏎\square⏎$$` | wA：块级数学 $$…$$ |
| 739 | `eqt` | `\begin{equation}⏎  □⏎\end{equation}` | `\begin{equation}⏎  \square⏎\end{equation}` | wA：equation 环境 |
| 745 | `eqs` | `\begin{equation*}⏎  □⏎\end{equation*}` | `\begin{equation*}⏎  \square⏎\end{equation*}` | wA：equation* 环境 |

## 14. 常用环境（Common Environment）（2 条）

| 行 | 触发（输入示例） | 输出（插入源码，□ = Tab 位） | 渲染效果 | 备注 |
|---|---|---|---|---|
| 754 | `case` | `\begin{cases} □, & □ \\ □, & □ \end{cases}` | $\begin{cases} \square, & \square \\ \square, & \square \end{cases}$ |  |
| 759 | `ali` | `\begin{aligned}⏎□ \\⏎\end{aligned}` | $\begin{aligned} \square \\ \square \end{aligned}$ |  |

## 15. 自适应括号（Auto Adaptive Close）（10 条）

| 行 | 触发（输入示例） | 输出（插入源码，□ = Tab 位） | 渲染效果 | 备注 |
|---|---|---|---|---|
| 768 | `ceil` | `\left\lceil □ \right\rceil ` | $\left\lceil \square \right\rceil$ |  |
| 773 | `floor` | `\left\lfloor □ \right\rfloor` | $\left\lfloor \square \right\rfloor$ |  |
| 779 | `@)` | `\left( □ \right) ` | $\left( \square \right)$ |  |
| 785 | `@\|` | `\left\| □ \right\| ` | $\left\vert \square \right\vert$ |  |
| 791 | `@\` | `\left. \square \right\|_{\square}` | $\left. x^2 \right\vert_{x=0}$ | 先输 @ 再输反斜杠；右侧竖线带下标 Tab 位 |
| 797 | `@}` | `\left\{ □ \right\} ` | $\left\{ \square \right\}$ |  |
| 803 | `set` | `\{ □ \}` | $\{ \square \}$ |  |
| 809 | `@]` | `\left[ □ \right] ` | $\left[ \square \right]$ |  |
| 815 | `@>` | `\left\langle □ \right\rangle ` | $\left\langle \square \right\rangle$ |  |
| 821 | `norm` | `\left\\| \square \right\\|\square` | $\left\| x \right\|$ | `$2` 是右侧竖线后的多余 Tab 位 |

## 16. 轻量片段（Lite Snippet）（7 条）

| 行 | 触发（输入示例） | 输出（插入源码，□ = Tab 位） | 渲染效果 | 备注 |
|---|---|---|---|---|
| 832 | `tag` | `\tag{□}` | `x=1 \tag{1}` | 已带反斜杠不触发；\tag 只能用于显示模式 |
| 837 | `xyb` | `(x, y)` | $(x, y)$ |  |
| 842 | `xyzb` | `(x, y, z)` | $(x, y, z)$ |  |
| 848 | `xn1` | `x_{n+1}` | $x_{n+1}$ |  |
| 854 | `rij` | `(x_n)_{n \in N}` | $(x_n)_{n \in N}$ |  |
| 860 | `abs` | `\left\vert □ \right\vert ` | $\left\vert \square \right\vert$ |  |
| 864 | `beg` | `\begin{□}⏎	⏎\end{□}` | `\begin{\square}⏎	\square⏎\end{\square}` | 行首（bA）自动展开；缩进为 Tab |

## 17. N 项求和/下标序列（N Series）（3 条）

| 行 | 触发（输入示例） | 输出（插入源码，□ = Tab 位） | 渲染效果 | 备注 |
|---|---|---|---|---|
| 874 | `comma` | `\alpha_1,\alpha_2,\cdots,\alpha_n` | $\alpha_1,\alpha_2,\cdots,\alpha_n$ | `$1` 默认 \alpha，可统一改符号 |
| 880 | `plus` | `k_1\alpha_1+k_2\alpha_2+\cdots+k_n\alpha_n` | $k_1\alpha_1+k_2\alpha_2+\cdots+k_n\alpha_n$ | k 与 \alpha 各自 Tab 位 |
| 885 | `i=n` | `i=1,2,\cdots,n` | $i=1,2,\cdots,n$ | j=n → j=1,2,\cdots,n；k=n 同理 |

## 18. 常用算子（Common Operator Snippet）（13 条）

| 行 | 触发（输入示例） | 输出（插入源码，□ = Tab 位） | 渲染效果 | 备注 |
|---|---|---|---|---|
| 892 | `taylor` | `\sum_{k=0}^{\infty} c_k (x-a)^k` | $\sum_{k=0}^{\infty} c_k (x-a)^k$ | 第 4 个 Tab 位默认引用第 1 位下标：c_k |
| 897 | `lim` | `\lim_{n \to \infty}` | $\lim_{n \to \infty}$ |  |
| 902 | `prod` | `\prod_{n=1}^{\infty} ` | $\prod_{n=1}^{\infty} a_n$ | `$4` 默认写了 VISUAL（UltiSnips 变量，VSCode 下为空） |
| 907 | `part` | `\frac{\partial V}{\partial x}` | $\frac{\partial V}{\partial x}$ |  |
| 913 | `diff` | `\frac{\mathrm{d}y}{\mathrm{d}x}` | $\frac{\mathrm{d}y}{\mathrm{d}x}$ |  |
| 919 | `2diff` | `\frac{\mathrm{d}^2y}{\mathrm{d}x^2}` | $\frac{\mathrm{d}^2y}{\mathrm{d}x^2}$ |  |
| 925 | `3diff` | `\frac{\mathrm{d}^3y}{\mathrm{d}x^3}` | $\frac{\mathrm{d}^3y}{\mathrm{d}x^3}$ |  |
| 931 | `dd` | `\mathrm{d}` | $\mathrm{d}$ |  |
| 936 | `buu` | `\bigcup_{i \in  I} ` | $\bigcup_{i \in I}$ |  |
| 941 | `bnn` | `\bigcap_{i \in  I} ` | $\bigcap_{i \in I}$ |  |
| 947 | `dint` | `\int_{-\infty}^{\infty} □ \mathrm{d}x` | $\int_{-\infty}^{\infty} \square \mathrm{d}x$ | `$3` 积分体、`$4` 微分变量 x |
| 953 | `cint` | `\int_{-\infty}^{\infty} □ \mathrm{d}x` | $\int_{-\infty}^{\infty} a(x) \mathrm{d}x$ | 家族：cint 定积分；coint → \oint_{C}；clint → \int_{C} … \mathrm{d}s；cbint → \iint\limits_{R} … \mathrm{d}A；ccint → \iiint\limits_{E} … \mathrm{d}V |
| 977 | `rank` | `\operatorname{rank}` | $\operatorname{rank}$ | 家族：rank、trace、svd、eye、ones、orth、rows、cols、zeros、diag、rref、hstack、vstack、nullspace、eigen、dim、lcm、gcd、atan2、softmax、eig、sign、const，均输出 \operatorname{名字} |

## 19. 大型模板（Big Snippet）（9 条）

| 行 | 触发（输入示例） | 输出（插入源码，□ = Tab 位） | 渲染效果 | 备注 |
|---|---|---|---|---|
| 984 | `bigdef` | `\begin{equation}⏎\begin{aligned}⏎□\colon □ &\longrightarrow □ \\⏎□ &\longmapsto □(□) = □⏎\end{aligned}⏎\end{equation}` | $\begin{aligned} f\colon X &\longrightarrow Y \\ x &\longmapsto f(x) = y \end{aligned}$ | `$6` 是 equation 的星号占位（空即 equation） |
| 995 | `bigmin` | `\begin{equation}⏎\begin{aligned}⏎\min &\quad f(x)\\⏎\text{s.t.} &\quad g(x) \leq 0\\⏎&\quad h(x) = 0\\⏎\end{aligned}⏎\end{equation}` | $\begin{aligned} \min &\quad f(x) \\ \text{s.t.} &\quad g(x) \leq 0 \\ &\quad h(x) = 0 \end{aligned}$ | `$4` 为 equation 的星号占位（空即 equation） |
| 1007 | `bigmax` | `\begin{equation}⏎\begin{aligned}⏎\max &\quad f(x)\\⏎\text{s.t.} &\quad g(x) \leq 0\\⏎&\quad h(x) = 0\\⏎\end{aligned}⏎\end{equation}` | $\begin{aligned} \max &\quad f(x) \\ \text{s.t.} &\quad g(x) \leq 0 \\ &\quad h(x) = 0 \end{aligned}$ | `$4` 为 equation 的星号占位（空即 equation） |
| 1020 | `Argmin` | `\begin{aligned}⏎\operatorname*{arg\,min}_{\beta}⏎&\quad f(x)  \\⏎\text{s.t.}⏎&\quad g(x) > 0  \\⏎\end{aligned}` | $\begin{aligned} \operatorname*{arg\,min}_{\beta} &\quad f(x) \\ \text{s.t.} &\quad g(x) > 0 \end{aligned}$ |  |
| 1031 | `Argmax` | `\begin{aligned}⏎\operatorname*{arg\,max}_{\beta}⏎&\quad f(x)  \\⏎\text{s.t.}⏎&\quad g(x) > 0  \\⏎\end{aligned}` | $\begin{aligned} \operatorname*{arg\,max}_{\beta} &\quad f(x) \\ \text{s.t.} &\quad g(x) > 0 \end{aligned}$ |  |
| 1041 | `deff` | `□\colon \mathbb{R} \to \mathbb{R}, x \mapsto ` | $\square\colon \mathbb{R} \to \mathbb{R}, x \mapsto$ |  |
| 1047 | `iid` | `\overset{\text{i.i.d.}}{\sim}` | $\overset{\text{i.i.d.}}{\sim}$ |  |
| 1052 | `defe` | `\overset{\underset{\mathrm{def}}{}}{=}` | $a\overset{\underset{\mathrm{def}}{}}{=}b$ |  |
| 1057 | `deft` | `\triangleq ` | $\triangleq$ |  |

## 20. 静态矩阵（Static Matrix）（8 条）

| 行 | 触发（输入示例） | 输出（插入源码，□ = Tab 位） | 渲染效果 | 备注 |
|---|---|---|---|---|
| 1067 | `pmat` | `\begin{pmatrix} ⏎      ⏎\end{pmatrix} ` | $\begin{pmatrix} \square \end{pmatrix}$ | 非自动：输入 pmat 后按 Tab 展开 |
| 1074 | `bmat` | `\begin{bmatrix} ⏎    □ ⏎\end{bmatrix} ` | $\begin{bmatrix} \square \end{bmatrix}$ | 非自动：按 Tab 展开 |
| 1081 | `vecC` | `\begin{bmatrix} x_1 \\ x_2 \\ \vdots \\ x_n \end{bmatrix}` | $\begin{bmatrix} x_1 \\ x_2 \\ \vdots \\ x_n \end{bmatrix}$ | 列向量；`$1` 默认 x，`$2` 默认 n |
| 1086 | `vecR` | `\begin{bmatrix} x_1, x_2, \cdots, x_n \end{bmatrix}` | $\begin{bmatrix} x_1, x_2, \cdots, x_n \end{bmatrix}$ |  |
| 1092 | `omis` | `\begin{bmatrix}1&1&\cdots&1\\1&1&\cdots&1\\\vdots&\vdots&\ddots&\vdots\\1&1&\cdots&1\end{bmatrix}` | $\begin{bmatrix} 1 & 1 & \cdots & 1 \\ 1 & 1 & \cdots & 1 \\ \vdots & \vdots & \ddots & \vdots \\ 1 & 1 & \cdots & 1 \end{bmatrix}$ | 4×4 全 1 省略矩阵（各 1 可改） |
| 1098 | `submat` | `\begin{bmatrix}⏎    a_{11} & a_{12} & \cdots & a_{1n} \\⏎    a_{21} & a_{22} & \cdots & a_{2n} \\⏎    \vdots & \vdots & \ddots & \vdots \\⏎    a_{n1} & a_{n2} & \cdots & a_{nn}⏎\end{bmatrix}` | $\begin{bmatrix} a_{11} & a_{12} & \cdots & a_{1n} \\ a_{21} & a_{22} & \cdots & a_{2n} \\ \vdots & \vdots & \ddots & \vdots \\ a_{n1} & a_{n2} & \cdots & a_{nn} \end{bmatrix}$ | `$1` 默认 a，行/列号 n |
| 1109 | `subplusmat` | `\begin{bmatrix}⏎    a_{11}+b_{11} & a_{12}+b_{12} & \cdots & a_{1n}+b_{1n} \\⏎    a_{21}+b_{21} & a_{22}+b_{22} & \cdots & a_{2n}+b_{2n} \\⏎    \vdots & \vdots & \ddots & \vdots \\⏎    a_{n1}+b_{n1} & a_{n2}+b_{n2} & \cdots & a_{nn}+b_{nn}⏎\end{bmatrix}` | $\begin{bmatrix} a_{11}+b_{11} & \cdots & a_{1n}+b_{1n} \\ \vdots & \ddots & \vdots \\ a_{n1}+b_{n1} & \cdots & a_{nn}+b_{nn} \end{bmatrix}$ | `$1` 默认 a，`$2` 默认 b |
| 1119 | `jacobi` | `\begin{bmatrix}\frac{\partial f_1}{\partial x_1}&\frac{\partial f_1}{\partial x_2}&\cdots&\frac{\partial f_1}{\partial x_n}\\\frac{\partial f_2}{\partial x_1}&\frac{\partial f_2}{\partial x_2}&\cdots&\frac{\partial f_2}{\partial x_n}\\\vdots&\vdots&\ddots&\vdots\\\frac{\partial f_m}{\partial x_1}&\frac{\partial f_m}{\partial x_2}&\cdots&\frac{\partial f_m}{\partial x_n}\end{bmatrix}` | $\begin{bmatrix} \frac{\partial f_1}{\partial x_1} & \cdots & \frac{\partial f_1}{\partial x_n} \\ \vdots & \ddots & \vdots \\ \frac{\partial f_m}{\partial x_1} & \cdots & \frac{\partial f_m}{\partial x_n} \end{bmatrix}$ | 雅可比矩阵；`$1` 默认 f，`$2` 默认 x，`$3` 默认 n |

## 21. 动态矩阵（Dynamic Matrix）（5 条）

| 行 | 触发（输入示例） | 输出（插入源码，□ = Tab 位） | 渲染效果 | 备注 |
|---|---|---|---|---|
| 1127 | `bmata2` | `\begin{bmatrix} □ & □ \\ □ & □ \end{bmatrix}` | $\begin{bmatrix} a & a \\ a & a \end{bmatrix}$ | b/p/v + mataN：N×N 矩阵，全部格子共用一个 Tab 位（输一次全填） |
| 1140 | `bmat2` | `\begin{bmatrix} □ & □ \\ □ & □ \end{bmatrix}` | $\begin{bmatrix} a & b \\ c & d \end{bmatrix}$ | b/p/v + matN：N×N 每格独立 Tab 位（gen_matrix） |
| 1148 | `bmatr2` | `\begin{bmatrix} □ & □ \\ □ & □ \end{bmatrix}` | $\begin{bmatrix} a & c \\ b & d \end{bmatrix}$ | b/p/v + matrN：转置顺序排列（gen_matrix_transposed） |
| 1156 | `vec2` | `\begin{bmatrix} □ \\ □ \end{bmatrix}` | $\begin{bmatrix} a \\ b \end{bmatrix}$ | vecN：N×1 列向量 |
| 1164 | `vecr2` | `\begin{bmatrix} □ & □ \end{bmatrix}` | $\begin{bmatrix} a & b \end{bmatrix}$ | vecrN：1×N 行向量 |

## 22. 通用文本片段（General）（2 条）

| 行 | 触发（输入示例） | 输出（插入源码，□ = Tab 位） | 渲染效果 | 备注 |
|---|---|---|---|---|
| 1173 | `box` | `┌───┐⏎│ □ │⏎└───┘` | `┌───┐⏎│ □ │⏎└───┘` | 纯文本片段：非自动（按 Tab）展开，画一个围绕光标文字的框 |
| 1181 | `table32` | `\| $1 \| $2 \|⏎\|---\|---\|⏎\| $3 \| $4 \|⏎\| $5 \| $6 \|⏎\| $7 \| $8 \|` | `\| $1 \| $2 \|⏎\|---\|---\|⏎\| $3 \| $4 \|⏎\| $5 \| $6 \|⏎\| $7 \| $8 \|` | tableRC：R 行 C 列 Markdown 表，如 table32→3 行 2 列；纯文本，自动展开 |

## 23. 2026-12-24 新增（数学建模常用）（13 条）

| 行 | 触发（输入示例） | 输出（插入源码，□ = Tab 位） | 渲染效果 | 备注 |
|---|---|---|---|---|
| 1191 | `PP` | `\mathbb{P}` | $\mathbb{P}$ | 前不能是字母/数字/反斜杠 |
| 1196 | `prop` | `\propto ` | $\propto$ |  |
| 1201 | `nabla` | `\nabla ` | $\nabla$ |  |
| 1206 | `notin` | `\notin ` | $\notin$ |  |
| 1211 | `mid` | `\mid ` | $\mid$ |  |
| 1216 | `subs` | `\subset ` | $\subset$ |  |
| 1221 | `sups` | `\supset ` | $\supset$ |  |
| 1226 | `boxed` | `\boxed{□}` | $\boxed{\square}$ |  |
| 1231 | `ubrace` | `\underbrace{□}_{□}` | $\underbrace{\square}_{\square}$ | `$1` 被括号内容、`$2` 下方标注 |
| 1236 | `obrace` | `\overbrace{□}^{□}` | $\overbrace{\square}^{\square}$ |  |
| 1241 | `qquad` | `\qquad ` | $\qquad$ |  |
| 1246 | `xrightarrow` | `\xrightarrow{□}` | $\xrightarrow{\square}$ |  |
| 1251 | `st` | `\text{s.t. }` | $\text{s.t. }$ |  |

