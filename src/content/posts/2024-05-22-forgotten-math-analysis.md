---
title:     那些将要被遗忘的数学知识
published: 2024-05-22
updated:   2024-05-31
tags:     [数学, 笔记]
category:  Post
pinned:    false
---

> 来源：[尹逊波](https://homepage.hit.edu.cn/yinxunbo)、[张超](https://homepage.hit.edu.cn/zhangchao?lang=zh)

以下略的是三年内没考过的。

---

## 一、微分方程

### 1 一阶线性微分方程秒杀公式

对于方程 $y' + P(x)y = Q(x)$，有通解公式（其中两处 $\int P(x)dx$ 取相同原函数就行）：

$$
y = e^{-\int P(x)dx}\left(C + \int Q(x)e^{\int P(x)dx}, dx\right), \quad C \in \mathbb{R}
$$

### 2 二阶常系数线性微分方程的解法

#### (1) 齐次方程的通解公式

都划到左侧，右侧为 $0$ 的方程就叫齐次方程。

先求常系数齐次方程 $y'' + Py' + Qy = 0$（$P, Q \in \mathbb{R}$）的通解：写出特征方程 $\lambda^2 + P\lambda + Q = 0$。

下面的 $c_1, c_2 \in \mathbb{R}$：

> [!Note] 我们为什么要强调在实数域呢？
> 复数域上，二次方程总有两个根（可能重根），所以齐次方程总有两个线性无关的特解；而在实数域上，二次方程可能没有实根（即有一对共轭复根）。（车轱辘话）

- 若 $P^2 - 4Q > 0$，有两个不等实根 $\lambda_1 \neq \lambda_2 \in \mathbb{R}$，则 $Y = c_1 e^{\lambda_1 x} + c_2 e^{\lambda_2 x}$
- 若 $P^2 - 4Q = 0$，有二重实根 $\lambda \in \mathbb{R}$，则 $Y = (c_1 + c_2 x)e^{\lambda x}$
- 若 $P^2 - 4Q < 0$，有一对共轭复根 $\lambda_{1,2} = \alpha \pm \beta i\ (\beta > 0)$，则 $Y = e^{\alpha x}(c_1\cos\beta x + c_2\sin\beta x)$

#### (2) 猜（科学地蒙）非齐次方程的特解

完整方程为：$y'' + Py' + Qy = T(x)$（非齐次通解为 $y = Y + y^*$）。

1. **待定系数法**（仅限常系数）：$T(x)$ 长啥样就蒙啥，遇到特征根重合再乘 $x^r$（$r$ 为对应特征值作为特征方程根的重数，$r = 0, 1, 2$），比如：
    - $T(x) = x^2$：若 $0$ 是 $r$ 重特征根，可猜 $y^* = x^r(Ax^2 + Bx + C)$（当 $Q \neq 0$ 即 $r = 0$ 时直接猜 $Ax^2 + Bx + C$）
    - $T(x) = e^{kx}$（如 $e^x$）：若 $k$ 是 $r$ 重特征根，可猜 $y^* = Ax^r e^{kx}$（如 $T(x) = e^x$，不是特征根猜 $Ae^x$，单根猜 $Axe^x$，二重根猜 $Ax^2 e^x$）
    - $T(x) = \cos\beta x$（或 $\sin\beta x$）：若 $\pm\beta i$ 不是特征根（$r = 0$），猜 $y^* = A\cos\beta x + B\sin\beta x$；若是特征根（$r = 1$），猜 $y^* = x(A\cos\beta x + B\sin\beta x)$（注意正余弦，此处要搭配**各自独立**的待定系数 $A, B$）
2. **通用做法：常数变易法（利用 Wronski 行列式）**（对变系数方程 $y'' + P(x)y' + Q(x)y = T(x)$ 同样适用）：
    - 先从对应齐次方程中找到两个**线性无关**的特解 $y_1, y_2$；
    - 计算 Wronski 行列式 $W(x) = \begin{vmatrix} y_1 & y_2 \\ y_1' & y_2' \end{vmatrix} = y_1 y_2' - y_2 y_1' \neq 0$；
    - $\begin{cases} u_1 = -\int \dfrac{y_2 T(x)}{W(x)}, dx \\[8pt] u_2 = +\int \dfrac{y_1 T(x)}{W(x)}, dx \end{cases} \implies y^* = u_1 y_1 + u_2 y_2$

### 3 其他具有明显特征的微分方程

1. 伯努利方程

2. 欧拉方程

---

## 二、空间曲线/曲面的切线、法平面/切平面、法线

略。

---

## 三、多元函数的极值

### 1 无条件极值

设 $z = f(x, y)$ 具有二阶连续偏导数：

- **必要条件（先找驻点）**：令 $f_x(x_0, y_0) = 0,\ f_y(x_0, y_0) = 0$ 求得驻点 $(x_0, y_0)$。
- **充分条件**：记 $A = f_{xx}(x_0, y_0),\ B = f_{xy}(x_0, y_0),\ C = f_{yy}(x_0, y_0)$：
  - 若 $AC - B^2 > 0$，则 $(x_0, y_0)$ 为极值点：当 $A > 0$ 时是**极小值**，当 $A < 0$ 时是**极大值**；
  - 若 $AC - B^2 < 0$，则不是极值点（鞍点）；
  - 若 $AC - B^2 = 0$，则不能用，用定义或更高阶展开判断。

### 2 Lagrange 乘子法

略。

---

## 四、方向导数

略。

---

## 五、重积分与曲线曲面积分

### 1 第一型曲线积分

是对**弧长**的积分（与方向无关，化为定积分时**积分下限必须小于上限**）。

对平面曲线（参数方程 $x = x(t), y = y(t)$、显式方程 $y = f(x)$ 或极坐标 $r = r(\theta)$）有以下弧长微元的转化：

$$
ds = \sqrt{(x'(t))^2 + (y'(t))^2}, dt = \sqrt{1 + (f'(x))^2}, dx = \sqrt{r^2(\theta) + (r'(\theta))^2}, d\theta
$$

若为空间曲线参数方程，则为 $ds = \sqrt{(x'(t))^2 + (y'(t))^2 + (z'(t))^2}, dt$。

### 2 第二型曲线积分

是对**坐标**的积分（与曲线方向有关）。

通用做法是直接代参数方程化为定积分（从起点参数积到终点参数）；若为**平面封闭曲线**且所围闭区域内偏导连续、无奇点，可使用格林公式（不闭则补线，有奇点则挖洞；空间封闭曲线用斯托克斯公式）。

### 3 第一型曲面积分

是对**面积**的积分（与曲面侧无关）。

对显式曲面 $z = z(x, y)$ 或隐式曲面 $F(x, y, z) = 0\ (F_z' \neq 0)$，向 $Oxy$ 面投影有如下面积微元的转化：

$$
dS = \sqrt{1 + (z_x')^2 + (z_y')^2}, dxdy = \frac{1}{\lvert F_z' \rvert}\sqrt{(F_x')^2 + (F_y')^2 + (F_z')^2}, dxdy
$$

### 4 第二型曲面积分

是对**坐标**（有向曲面）的积分，详见高斯公式（适用于封闭曲面且内部无奇点；不封闭可 *补面* 或投影到坐标面计算）。

### 5 Riemann 积分的物理应用

设物体密度为 $\mu(P)$，质量为 $M = \int_{\Omega} \mu(P), d\Omega$，要求的物体是啥，$\Omega$ 就是啥。

比如平面薄片就是二重积分（$d\Omega = dxdy$）；空间立体就是三重积分（$d\Omega = dxdydz$）；曲线构件就是第一型曲线积分（$d\Omega = ds$）；空间曲面薄壳就是第一型曲面积分，注意把面积微元 $dS$ 投影换成 $dxdy$ 时，要乘上 $\sqrt{1 + (z_x')^2 + (z_y')^2}$。

1. 质心：$\bar{t} = \dfrac{\int_{\Omega} t\mu(P), d\Omega}{M}, \quad t = x, y, z$
2. 转动惯量（被积项乘到转轴距离的平方）：对 $x$ 轴 $I_x = \int_{\Omega}(y^2 + z^2)\mu(P), d\Omega$，对 $y, z$ 轴同理（若为 $Oxy$ 平面薄片则 $z = 0$）。

---

## 六、曲线积分与路径无关的等价条件

设函数 $P(x, y), Q(x, y)$ 在**平面单连通区域** $D$（内部无“洞”）内具有连续的一阶偏导数，则以下四条等价：

1. 对 $D$ 内任一分段光滑闭曲线 $C$，有 $\oint_{C} P, dx + Q, dy = 0$
2. 曲线积分 $\int_{L} P, dx + Q, dy$ 在 $D$ 内与路径无关（仅与起点、终点有关）
3. 在 $D$ 内存在可微函数 $u(x, y)$，使得**全微分** $du = P, dx + Q, dy$ 恒成立
4. 在 $D$ 内处处成立 $\dfrac{\partial P}{\partial y} = \dfrac{\partial Q}{\partial x}$（即二维向量场 $\mathbf{F} = (P, Q)$ 的旋度为零）

注：在一般连通区域上，前 3 条依然互相等价，且能推出第 4 条；但由第 4 条反推前 3 条**必须要求区域单连通**。经典反例 $\frac{-y, dx + x, dy}{x^2 + y^2}$ 在原点无定义，挖去原点后区域有“洞”（非单连通），此时虽然处处满足 $\frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x}$，但绕原点的闭路积分为 $2\pi \neq 0$。

学完 Stokes 公式，能将上述结论推广到三维空间：设 $P, Q, R$ 在**空间一维单连通区域**（线单连通区域，即任一闭曲线都可在区域内连续收缩为一点，无贯穿“柱洞”）$\Omega$ 内具有连续的一阶偏导数，记 $\mathbf{F} = (P, Q, R)$，则以下四条等价：

1. 对 $\Omega$ 内任一分段光滑闭曲线 $C$，有 $\oint_{C} P, dx + Q, dy + R, dz = 0$
2. 曲线积分 $\int_{L} P, dx + Q, dy + R, dz$ 在 $\Omega$ 内与路径无关
3. 在 $\Omega$ 内存在可微函数 $u(x, y, z)$，使得 $du = P, dx + Q, dy + R, dz$
4. 在 $\Omega$ 内处处有 $\operatorname{rot}\mathbf{F} = \nabla \times \mathbf{F} = \mathbf{0}$

---

## 七、无穷级数

### 1 正项级数敛散性判别法

设 $u_n > 0, v_n > 0$：

- **比较判别法（极限形式）**

若 $\lim\limits_{n\to\infty}\dfrac{u_n}{v_n} = C$，则：

- 若 $0 < C < +\infty$（有限正数），则 $\sum u_n$ 与 $\sum v_n$ **同敛散**；
- 若 $C = 0$（$u_n$ 更小），则当 $\sum v_n$ 收敛时，$\sum u_n$ **必收敛**（当 $\sum u_n$ 发散时，$\sum v_n$ 必发散；反之无法判断）；
- 若 $C = +\infty$（$u_n$ 更大），则当 $\sum v_n$ 发散时，$\sum u_n$ **必发散**（当 $\sum u_n$ 收敛时，$\sum v_n$ 必收敛；反之无法判断）。

- **比值判别法（D'Alembert）**

若 $\lim\limits_{n\to\infty}\dfrac{u_{n + 1}}{u_n} = \rho$，则：若 $\rho < 1$，级数收敛；若 $\rho > 1$（含 $+\infty$），级数发散；若 $\rho = 1$，无法判断。

适用于具有阶乘（$n!$）或指数形式的级数。

- **根值判别法（Cauchy）**

若 $\lim\limits_{n\to\infty}\sqrt[n]{u_n} = \rho$，则：若 $\rho < 1$，级数收敛；若 $\rho > 1$（含 $+\infty$），级数发散；若 $\rho = 1$，无法判断。

适用于含 $n$ 次幂的项。

- **Raabe 判别法**（比值法 $\rho = 1$ 时常用：$\lim\limits_{n\to\infty} n\left(\frac{u_n}{u_{n+1}} - 1\right) = R$，$R > 1$ 收敛，$R < 1$ 发散）

- **积分判别法**

### 2 任意项级数敛散性判别法

- **绝对收敛 & 条件收敛**：
  - **绝对收敛**：$\sum |u_n|$ 收敛（此时原级数 $\sum u_n$ 必收敛）；
  - **条件收敛**：原级数 $\sum u_n$ 收敛，但加了绝对值后 $\sum |u_n|$ 发散。

- **交错级数的 Leibniz 判别法**

若交错级数 $\sum\limits_{n = 1}^{\infty}(-1)^{n - 1}u_n\ (u_n > 0)$ 中，$u_n$ 单调不增（即 $u_n \ge u_{n+1}$，相等也可以）且 $\lim\limits_{n\to\infty} u_n = 0$，则该交错级数收敛。

### 3 幂级数（在收敛区间内，逐项求导、逐项积分可与求和互换顺序，收敛半径不变）

1. **定义**

    形如 $\sum\limits_{n = 0}^{\infty}a_n x^n,\ \sum\limits_{n = 0}^{\infty}a_n (x - x_0)^n$ 的函数项级数，分别称为关于 $x$ 和 $(x - x_0)$ 的幂级数，其中常数 $a_n\ (n = 0, 1, 2, \dots)$ 为幂级数的系数。

2. **幂级数的 Abel 定理（用于引出收敛半径）**

    对幂级数 $\sum\limits_{n = 0}^{\infty}a_n x^n$：

    - 当 $x = x_0\ (x_0 \neq 0)$ 时收敛，则对一切满足 $|x| < |x_0|$ 的 $x$ 均**绝对收敛**；
    - 当 $x = x_0$ 时发散，则对一切满足 $|x| > |x_0|$ 的 $x$ 均**发散**。

由此存在分界非负实数（或 $+\infty$）$R = \sup\{|x| : \sum a_n x^n \text{ 收敛}\}$ 称为**收敛半径**：当 $|x| < R$ 时绝对收敛，$|x| > R$ 时发散；端点 $x = \pm R$ 处的敛散性需单独检验，合起来才是**收敛域**。常用公式：若 $\lim\limits_{n\to\infty}\left|\dfrac{a_{n+1}}{a_n}\right| = \rho$（或 $\lim\limits_{n\to\infty}\sqrt[n]{|a_n|} = \rho$），则 $R = \dfrac{1}{\rho}$。

1. **幂级数的展开与求和**

    若函数 $f(x)$ 在 $x_0$ 处具有任意阶导数，则其在 $x_0$ 处的 Taylor 级数为：

    $$
    \sum\limits_{n = 0}^{\infty} \frac{f^{(n)}(x_0)}{n!} (x - x_0)^n
    $$

    当且仅当余项 $R_n(x) \to 0$ 时，$f(x)$ 在该邻域内等于其 Taylor 级数。

    间接展开：利用四则运算、变量代换、逐项求导或逐项积分，转化为已知的基本 Maclaurin 展开式。

    幂级数的基本展开（求和）式：

    - $\sum\limits_{n = 0}^{\infty} \dfrac{x^n}{n!} = e^x, \quad x \in (-\infty, +\infty)$
    - $\sum\limits_{n = 0}^{\infty} \dfrac{(-1)^n x^{2n + 1}}{(2n + 1)!} = \sin x, \quad x \in (-\infty, +\infty)$
    - $\sum\limits_{n = 0}^{\infty} \dfrac{(-1)^n x^{2n}}{(2n)!} = \cos x, \quad x \in (-\infty, +\infty)$
    - $1 + \sum\limits_{n = 1}^{\infty} \dfrac{\alpha(\alpha - 1)(\alpha - 2)\cdots(\alpha - n + 1)}{n!} x^n = (1 + x)^\alpha, \quad x \in (-1, 1)$
    - $\sum\limits_{n = 0}^{\infty} x^n = \dfrac{1}{1 - x}, \quad x \in (-1, 1)$

### 4 Fourier 级数

1. **正交函数系**

    称 $1, \cos(nx), \sin(nx)\ (n = 1, 2, \dots)$ 是 $[-\pi, \pi]$ 上的一组三角正交函数系。

    任意两个**不同**函数乘积在 $[-\pi, \pi]$ 上的定积分为 $0$；自身平方在 $[-\pi, \pi]$ 上的积分满足 $\int_{-\pi}^{\pi} 1^2, dx = 2\pi$，$\int_{-\pi}^{\pi} \cos^2(nx), dx = \int_{-\pi}^{\pi} \sin^2(nx), dx = \pi\ (n \ge 1)$。

2. **定义**

    若函数 $f(x)$ 以 $2\pi$ 为周期，且在 $[-\pi, \pi]$ 上可积，定义系数 $(n = 1, 2, \dots)$：

    - $a_0 = \dfrac{1}{\pi}\int_{-\pi}^{\pi}f(x), dx$
    - $a_n = \dfrac{1}{\pi}\int_{-\pi}^{\pi}f(x)\cos(nx), dx$
    - $b_n = \dfrac{1}{\pi}\int_{-\pi}^{\pi}f(x)\sin(nx), dx$

    则称 $F(x) = \dfrac{a_0}{2} + \sum\limits_{n = 1}^{\infty}\bigl(a_n\cos(nx) + b_n\sin(nx)\bigr)$ 为 $f(x)$ 的 Fourier 级数，记作 $f(x) \sim F(x)$（逐段光滑时，连续点处收敛于 $f(x)$，间断点处收敛于 $\frac{f(x^-) + f(x^+)}{2}$）。

    特殊情况：

    - 若 $f(x)$ 是奇函数，$a_0 = a_n = 0$，称 $F$ 为“正弦级数”，$F(x) = \sum\limits_{n = 1}^{\infty}b_n\sin(nx)$，其中 $b_n = \dfrac{2}{\pi}\int_0^{\pi} f(x)\sin(nx), dx$
    - 若 $f(x)$ 是偶函数，$b_n = 0$，称 $F$ 为“余弦级数”，$F(x) = \dfrac{a_0}{2} + \sum\limits_{n = 1}^{\infty}a_n\cos(nx)$，其中 $a_n = \dfrac{2}{\pi}\int_0^{\pi} f(x)\cos(nx), dx\ (n = 0, 1, 2, \dots)$

---
