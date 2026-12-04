---
title:     概率论与数理统计复习
published: 2024-11-07
updated:   2024-11-09
tags:     [数学, 笔记]
category:  Post
pinned:    false
---

## 1 普通随机变量

### 1.1 常见随机变量的形式

#### 1.1.1 离散型随机变量的形式及其分布列

|分布形式|表达式|概率（分布列）|数学期望|方差|
|:-:|:-:|:-:|:-:|:-:|
|二项分布|$X \sim B(n, p)$ ($0 < p < 1$)|$P(X = k) = C_{n}^{k} p^k (1 - p)^{n - k},\ k = 0, 1, \dots, n$|$np$|$np(1 - p)$|
|泊松分布|$X \sim P(\lambda)$ ($\lambda > 0$)|$P(X = k) = \frac{\lambda^k e^{-\lambda}}{k!},\ k = 0, 1, 2, \dots$|$\lambda$|$\lambda$|
|几何分布|$X \sim G(p)$ ($0 < p < 1$)|$P(X = k) = p(1 - p)^{k - 1},\ k = 1, 2, \dots$|$\frac{1}{p}$|$\frac{1 - p}{p^2}$|

#### 1.1.2 一维连续型随机变量的概率密度函数及其形式和分布函数

|分布形式|表达式|概率密度函数|分布函数|数学期望|方差|
|:-:|:-:|:-:|:-:|:-:|:-:|
|均匀分布|$X \sim U[a, b]$ ($a < b$)|$f(x) = \begin{cases} \frac{1}{b - a}, & a \leq x \leq b \\ 0, & \text{其他} \end{cases}$|$F(x) = \begin{cases} 0, & x < a \\ \frac{x - a}{b - a}, & a \leq x < b \\ 1, & x \geq b \end{cases}$|$\frac{a + b}{2}$|$\frac{(b - a)^2}{12}$|
|指数分布|$X \sim E(\lambda)$ ($\lambda > 0$)|$f(x) = \begin{cases} \lambda e^{-\lambda x}, & x > 0 \\ 0, & x \leq 0 \end{cases}$|$F(x) = \begin{cases} 1 - e^{-\lambda x}, & x > 0 \\ 0, & x \leq 0 \end{cases}$|$\frac{1}{\lambda}$|$\frac{1}{\lambda^2}$|

此外，正态分布 $X \sim N(\mu, \sigma^2)$（$\sigma > 0$）的概率密度函数应该记住：

$$
f(x) = \frac{1}{\sqrt{2\pi}\sigma} e^{-\frac{(x - \mu)^2}{2\sigma^2}}, \quad -\infty < x < +\infty
$$

其数学期望为 $E(X) = \mu$，方差为 $D(X) = \sigma^2$。

### 1.2 二维随机变量函数的分布

#### 1.2.1 联合分布 - 卷积公式

> 这是一个小细节，适用于求相互独立的两个连续型随机变量之和的分布，不用同分布。

若连续型随机变量 $X_1, X_2$ **相互独立**，概率密度函数分别为 $f_{X_1}(x), f_{X_2}(x)$，令 $Y = X_1 + X_2$，则：

$$
f_Y(y) = \int_{-\infty}^{+\infty} f_{X_1}(t) f_{X_2}(y - t)\,dt
$$

#### 1.2.2 一般情况

设二维连续型随机变量 $(X, Y)$ 的联合概率密度函数为 $f(x, y)$，$Z = g(X, Y)$，令 $G = \{(x, y) \mid g(x, y) \leq z\}$，则：

$$
F_Z(z) = P(g(X, Y) \leq z) = P((X, Y) \in G) = \iint_G f(x, y)\,dxdy.
$$

### 1.3 条件分布

二维连续型随机变量 $(X, Y)$ 的概率密度函数是 $f(x, y)$。对任意使 $f_Y(y) > 0$ 的 $y$，条件分布函数为：

$$
F_{X|Y}(x \mid y) = P(X \leq x \mid Y = y) = \int_{-\infty}^{x} \frac{f(u, y)}{f_Y(y)}\,du.
$$

### 1.4 独立性充要条件

对一般二维随机变量 $(X, Y)$，相互独立的充要条件是对任意 $(x, y) \in \mathbb{R}^2$ 有 $F(x, y) = F_X(x)F_Y(y)$。

对于二维连续型随机变量 $(X, Y)$，这等价于概率密度函数几乎处处满足：

$$
f(x, y) = f_X(x)f_Y(y)
$$

### 1.5 泊松分布的再生性

> 对于**有限个**随机变量，只要相互独立且均服从泊松分布，其和仍服从泊松分布，参数相加即可。

若 $X \sim P(\alpha), Y \sim P(\beta)$，且 $X, Y$ **相互独立**，则：

$$
Z = X + Y \sim P(\alpha + \beta)
$$

## 2 随机变量的数字特征

### 2.1 伽马函数

是用于计算反常积分的函数，常见于概率论。定义：对 $\alpha > 0$，形如

$$\Gamma(\alpha) = \int_{0}^{+\infty} x^{\alpha - 1} e^{-x}\,dx$$

的函数叫做伽马函数。

性质：

- $\Gamma(\alpha + 1) = \alpha\Gamma(\alpha)$（$\alpha > 0$）；
- $\Gamma\left(\frac{1}{2}\right) = \sqrt{\pi}$；
- $\Gamma(n + 1) = n!$（$n \in \mathbb{N}$）。

### 2.2 协方差与相关系数

$$
\begin{aligned}
\text{Cov}(X, Y) &= E(XY) - E(X)E(Y) \\
\rho_{XY} &= \frac{\text{Cov}(X, Y)}{\sqrt{D(X)D(Y)}} \quad (D(X) > 0,\ D(Y) > 0).
\end{aligned}
$$

### 2.3 中心极限定理

若 $X_1, X_2, \dots, X_n$ **独立同分布**，且具有有限数学期望 $E(X_i) = \mu$ 与有限非零方差 $D(X_i) = \sigma^2 > 0$，则当 $n$ 足够大时，有

$$
\frac{\sum_{i = 1}^{n} X_i - n\mu}{\sqrt{n}\sigma} \xrightarrow{d} N(0, 1),
$$

即 $\sum_{i = 1}^{n} X_i$ **近似服从** $N(n\mu, n\sigma^2)$。

## 3 参数估计与不等式

### 3.1 切比雪夫不等式

若 $E(X) = \mu, D(X) = \sigma^2$，则对任意 $\varepsilon > 0$：

$$
P(|X - \mu| < \varepsilon) \geq 1 - \frac{\sigma^2}{\varepsilon^2} \quad \left(\text{等价于 } P(|X - \mu| \geq \varepsilon) \leq \frac{\sigma^2}{\varepsilon^2}\right).
$$

### 3.2 两个点估计

#### 3.2.1 矩估计

求单个未知参数 $\alpha$ 的矩估计：令总体一阶原点矩 $\mu_1 = E(X) = f(\alpha)$，反解出 $\alpha = f^{-1}(\mu_1)$；用样本一阶原点矩 $A_1 = \bar{X}$ 替代 $\mu_1$，即得矩估计量：

$$
\hat{\alpha} = f^{-1}(\bar{X}).
$$

#### 3.2.2 极大似然估计（MLE）

> 题目中会告诉你对谁求极大似然估计，有 $\theta$ 的，有（正态分布）$\mu, \sigma^2$ 的。

1. 构造似然函数：连续型为 $L(\theta) = \prod_{i = 1}^{n} f(x_i; \theta)$（离散型为 $L(\theta) = \prod_{i = 1}^{n} P(X = x_i; \theta)$）；
2. 取对数求 $\ln L(\theta)$ 的最大值点：解似然方程 $\frac{d\ln L(\theta)}{d\theta} = 0$（多参数时令各偏导数为 $0$），并验证驻点确为最大值点；将样本观测值 $x_i$ 换为样本随机变量 $X_i$ 即得估计量；
3. 若似然方程 $\frac{d\ln L(\theta)}{d\theta} = 0$ 无解（常见于未知参数出现在分布支撑区间的边界上，使得 $L(\theta)$ 关于参数单调），则直接回到定义在参数可行域的边界上求 $L(\theta)$ 的最大值：

> 例如当分布支撑满足 $a \leq x_1, x_2, \dots, x_n \leq b$（如均匀分布 $U[a, b]$）：
>
> - 若 $L$ 关于下界 $a$ 单调递增且 $a \leq \min_i x_i$，则 $\hat{a} = x_{(1)} = \min_{1 \leq i \leq n} x_i$；
> - 若 $L$ 关于上界 $b$ 单调递减且 $b \geq \max_i x_i$，则 $\hat{b} = x_{(n)} = \max_{1 \leq i \leq n} x_i$。

### 3.3 无偏估计

对未知参数 $\alpha$ 进行点估计时，若估计量 $\hat{\alpha}$ 满足 $E(\hat{\alpha}) = \alpha$（对参数空间内一切 $\alpha$ 成立），则称 $\hat{\alpha}$ 是 $\alpha$ 的无偏估计量。

### 3.4 正态总体均值的置信区间

若总体 $X \sim N(\mu, \sigma^2)$，抽取容量为 $n$ 的简单随机样本，样本均值为 $\bar{X}$，样本方差（修正样本方差）为 $S^2 = \frac{1}{n - 1}\sum_{i = 1}^{n}(X_i - \bar{X})^2$：

- 当总体方差 $\sigma^2$ **未知**时，$\mu$ 在置信水平为 $1 - \alpha$ 下的置信区间为

$$
\left[\bar{X} - t_{\frac{\alpha}{2}}(n - 1) \cdot \frac{S}{\sqrt{n}},\ \bar{X} + t_{\frac{\alpha}{2}}(n - 1) \cdot \frac{S}{\sqrt{n}}\right]
$$

- 当总体方差 $\sigma^2$ **已知**时，$\mu$ 在置信水平为 $1 - \alpha$ 下的置信区间为

$$
\left[\bar{X} - z_{\frac{\alpha}{2}} \cdot \frac{\sigma}{\sqrt{n}},\ \bar{X} + z_{\frac{\alpha}{2}} \cdot \frac{\sigma}{\sqrt{n}}\right]
$$

其中 $t_{\frac{\alpha}{2}}(n - 1)$ 与 $z_{\frac{\alpha}{2}}$ 分别为 $t(n - 1)$ 分布与标准正态分布 $N(0, 1)$ 的上 $\frac{\alpha}{2}$ 分位点。

## 4 数理统计

### 4.1 简单随机样本的分布

#### 4.1.1 卡方分布

若 $X_1, X_2, \dots, X_n$ **相互独立**，且均服从标准正态分布 $N(0, 1)$，则

$$
Y = \sum_{i = 1}^{n} X_i^2 \sim \chi^2(n).
$$

称 $Y$ 服从自由度为 $n$ 的卡方分布。其期望为 $E(Y) = n$，方差为 $D(Y) = 2n$。

#### 4.1.2 $t$ 分布

若 $X \sim N(0, 1)$，$Y \sim \chi^2(n)$，且 $X$ 与 $Y$ **相互独立**，则称

$$
T = \frac{X}{\sqrt{Y / n}} = X\sqrt{\frac{n}{Y}}
$$

服从自由度为 $n$ 的 $t$ 分布，记作 $T \sim t(n)$。
