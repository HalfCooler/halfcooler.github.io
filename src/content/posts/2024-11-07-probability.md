---
title:     概率论与数理统计复习
published: 2024-11-07
updated:   2024-11-09
tags:     [数学]
category:  Post
pinned:    false
---

## 为了防止标题太大，这里加一个二级标题

### 1 普通随机变量

#### 1.1 常见随机变量的形式

##### 1.1.1 离散型随机变量的形式及其分布列

|分布形式|表达式|概率|数学期望|方差|
|:-:|:-:|:-:|:-:|:-:|
|二项分布|$X \sim B(n, p)$ |$P(X = k) = C_{k}^{n} p^k (1 - p)^{n - k}$| $np$ | $np(1-p$) |
|泊松分布|$X \sim P(\lambda)$|$\begin{aligned}P(X = k) = \frac{\lambda^k e^{-\lambda}}{k!}\end{aligned}$| $\lambda$ | $\lambda$ |
|几何分布|$X \sim G(p)$|$P(X = k) = p(1 - p)^{k - 1}$| $\frac{1}{p}$ | $\frac{1 - p}{p^2}$ |

##### 1.1.2 一维连续型随机变量的概率密度函数及其形式和分布函数

|分布形式|表达式|概率密度函数|分布函数|数学期望|方差|
|:-:|:-:|:-:|:-:|:-:|:-:|
|均匀分布|$X \sim U[a, b]$|$f(x) = \begin{aligned} \left\{ \begin{array}{lr} \frac{1}{b - a}, a \leq x \leq b \\ 0, 其他 \end{array}\right .\end{aligned}$|$F(x) = \begin{aligned} \left\{ \begin{array}{lr} 0, x < a \\ \frac{x - a}{b - a}, a \leq x \leq b \\ 1, x > b \end{array}\right .\end{aligned}$| $\frac{a + b}{2}$ | $\frac{(b - a)^2}{12}$ |
|指数分布|$X \sim E(\lambda)$|$f(x) = \begin{aligned} \left\{ \begin{array}{lr} \lambda e^{-\lambda x}, x > 0 \\ 0, x \leq 0 \end{array}\right .\end{aligned}$ |.| $\frac{1}{\lambda}$ | $\frac{1}{\lambda^2}$ |

此外，正态分布的概率密度函数应该记住：

$$
f(x) = \frac{1}{\sqrt{2\pi}\sigma} e^{-\frac{(x - \mu)^2}{2\sigma^2}}
$$

#### 1.2 二维随机变量函数的分布

##### 1.2.1 联合分布 - 卷积定理

> 这是一个小细节，适用于求 $X+Y$ 独立同分布，不同分布也行。

若 $X_1 \sim f(t), X_2 \sim g(t), Y = X_1 + X_2$，则：

$$
f_Y(y) = \int_{-\infty}^{+\infty}f(t)g(y - t)dt
$$

##### 1.2.2 一般情况

设 $Z = g(X, Y)$，

$$
F_Z(z) = P(g(X, Y) \leq z) = P((X, Y) \in G) = \iint_G f(x, y)dxdy.
$$

#### 1.3 条件分布

二维连续随机变量 $(X, Y)$ 的概率密度函数是 $f(x, y)$。当求 $P(X \leq x | Y = y)$ 时，有：

$$
P = F_{X|Y}(x|y) = \int_{-\infty}^{x} \frac{f(u, y)}{f_Y(y)} du.
$$

#### 1.4 独立性充要条件

$f(x, y) = f_X(x)f_Y(y)$

#### 1.5 泊松分布的再生性

> 对于任意多的随机变量，只要相互独立，参数加起来。

$$
X \sim P(\alpha), Y \sim P(\beta), Z = X + Y \sim P(\alpha + \beta)
$$

### 2 随机变量的数字特征

#### 2.1 伽马函数

是用于计算反常积分的函数，常见于概率论。定义：形如

$$\Gamma(\alpha) = \int_{0}^{+\infty} x^{\alpha - 1} e^{-x} dx$$

的函数叫做伽马函数。

性质：

- $\Gamma(\alpha + 1) = \alpha\Gamma(\alpha)$;
- $\Gamma(\frac{1}{2}) = \sqrt{\pi}$;
- $\Gamma(n + 1) = n!$;

#### 2.2 协方差与相关系数

$$
\text{Cov}(X, Y) = E(XY) - E(X)E(Y) \\
\rho = \frac{\text{Cov}(X, Y)}{\sqrt{D(X)D(Y)}}.
$$

#### 2.3 中心极限定理

$X_i$ 当 $n$ 足够大时，

$$
\sum_{i = 1}^{n} X_i \sim N(n\mu, n\sigma^2).
$$

### 3 概率估计

#### 3.1 切比雪夫不等式

若 $E(X) = \mu, D(X) = \sigma^2$，则：

$$
P(|x - \mu| < \epsilon) \geq 1 - \frac{\sigma^2}{\epsilon^2}.
$$

#### 3.2 两个点估计

##### 3.2.1 矩估计

求一个变量 $\alpha$ 的矩估计：$\mu = E(X)$，得出 $\mu = f(\alpha) \Rightarrow \hat{\alpha} = f(A), \mu \Rightarrow \bar{X},  A = \bar{X}.$

##### 3.2.2 极大似然估计办法 **MLE**

> 题目中会告诉你对谁求极大似然估计，有 $\theta$ 的，有（正态分布）$\mu, \sigma^2$ 的。

1. 求似然函数 $\begin{aligned}L(\theta) = \prod_{i = 1}^{n}f(x_i; \theta);\end{aligned};$
2. 求 $\ln{L}$，的驻点，驻点值即估计量。
3. 若 $\ln{L} = 0$ 无解，则：

> 必然 $\exist a, b \space \text{s. t.} \space a \leq x_1, x_2, \dots, x_n \leq b$
> 若待求估计量在 $a$ 处，则 $\hat{a} = x_{(1)}, b$ 同理。

#### 3.3 无偏估计

当对变量 $\alpha$ 测试时，当 $E(\hat{\alpha}) = \alpha$ 时，就是无偏估计。

#### 3.4 正态变量的置信

若总体 $X \sim N(\mu, \sigma^2)$，抽取样本数为 $n$，测得样本均值 $\bar{X}$，样本方差是 $s^2$ 是已知的，当总体方差 $\sigma^2$ 未知时，估计 $\mu$ 在置信度为 $1 - \alpha$ 的置信区间应该是

$$
[\bar{X} \pm t_{\frac{\alpha}{2}}(n - 1) \cdot \sqrt{\frac{s^2}{n}}]
$$

当总体方差 $\sigma^2$ 已知时，设 $Z \sim N(0, 1)$，则置信区间是

$$
[\bar{X} \pm z_\frac{\alpha}{2} \sqrt{\frac{\sigma^2}{n}}]
$$

### 4 数理统计

#### 4.1 简单随机样本的分布

##### 4.1.1 卡方分布

$$
X_i \sim N(0, 1), \\
Y = \sum_{i = 1}^{n} X_i^2 \sim \chi^2(n).
$$

说：$Y$ 服从自由度为 $n$ 的卡方分布。期望 $E(Y) = n, D(Y) = 2n$。

##### 4.1.2 t 分布

若 $X \sim N(0, 1), Y \sim \chi^2(n)$，则称

$$
T = X\sqrt{\frac{n}{Y}}
$$

服从自由度是 $n$ 的 $t$ 分布。