---
title:     复变函数与积分变换回顾
published: 2024-11-02
updated:   2024-11-09
tags:     [数学]
category:  Post
pinned:    false
---

## Taylor级数

先说Taylor级数，是因为有些Laurent级数可以直接写。再复习一下经典Taylor级数吧！

### 通式

$f(x)$ 在 $x_0$ 处的Taylor展开式通式如下：

$$f(x) = \sum_{i = 1}^{n} \frac{f^{(n)}(x_0)}{n!} (x - x_0)^n + o(n)$$

一般写两三项后边写...就行，即：

$$f(x) = f(x_0) + f^{'}(x_0) (x - x_0) + \frac{1}{2}f^{''}(x_0) (x - x_0)^2 + \dots + \frac{1}{n!} f^{(n)}(x_0) (x - x_0)^n$$

### 常见的Maclaurin展开式(复变)

1. $$e^z = 1 + z + \frac{z^2}{2} + \frac{z^3}{3!} + \dots + \frac{z^n}{n!} + \dots, |z| < +\infty$$
2. $$\sin{z} = z - \frac{z^3}{3!} + \frac{z^5}{5!} + \dots + (-1)^m \frac{z^{2m + 1}}{(2m + 1)!} + \dots, |z| < +\infty$$
3. $$\cos{z} = 1 - \frac{z^2}{2} + \frac{z^4}{4!} + \dots + (-1)^m \frac{z^{2m}}{(2m)!} + \dots, |z| < +\infty$$
4. $$\ln(1 + z) =  z - \frac{z^2}{2} + \frac{z^3}{3} + \dots + (-1)^{n - 1} \frac{z^n}{n} + \dots, |z| < 1$$

### Taylor展开定理

如果 $f(z)$ 在 $D = \delta(z_0, R)$ 内解析，则在 $D$ 内，有：

$$a_n = \frac{f^{(n)}(z_0)}{n!} = \frac{1}{2\pi i}\oint_{C}\frac{f(z)}{(z - z_0)^{n + 1}}dz$$

其中第一项用于计算，后项用于证明。千万别忘了写上收敛区间 $|z - z_0| < R$！

**函数 $f(z)$ 在 $z_0$ 解析** 的充要条件是 **$f(z)$ 在 $z_0$ 附近可用Taylor级数表示**。

## Laurent级数

洛朗级数，也译成劳伦级数。我喜欢用后者，这玩意听起来得劲。

> 劳伦级数实际上解决了一个什么问题呢？我们知道，泰勒级数的收敛区间是 $|z - z_0| < R$。
>
> 也就是说，他只能解决一处大圆圈的问题。要是对一个只在某个圆环域区间解析的函数，泰勒级数就无能为力了。
>
> 劳伦级数就很好地解决了这个问题。它引入了负幂项，将里边不解析的地方给抠了。

也就是说，劳伦级数的定义是：形如

$$\sum_{n = -\infty}^{+\infty} a_n (z - z_0)^n$$

的级数叫做劳伦级数。显然， $a_n$ 是一个被称做“系数”的东西。

计算方法：

$$\sum_{n = -\infty}^{+\infty} a_n (z - z_0)^n = \sum_{n = 0}^{+\infty} a_n (z - z_0)^n + \sum_{n = 1}^{+\infty} a_{-n} (z - z_0)^{-n}$$

称正幂项为“解析部分”，负幂项为“主要部分”。 **针对级数有收敛域 $R_1 < |z - z_0| < R_2$**：具有一致收敛性，可以逐项积分、逐项求导。

### Laurent级数展开的唯一性

函数 $f(z)$ 在一圆环域 $D: R_1 < |z - z_0| < R_2 (0 \leq R_1 < R_2 \leq +\infty)$ 内解析，则：

$$f(z) = \sum_{n = -\infty}^{+\infty} a_n (z - z_0)^n, a_n = \frac{1}{2\pi i}\oint_{C}\frac{f(z)}{(z - z_0)^{n + 1}} dz (n = 0, \pm 1, \pm 2, \dots)$$


### 有理函数的Laurent展开

针对一个**有理函数（形式：多项式比多项式）**，求Laurent级数时我们遵循以下步骤：

1. “裂开”成

## 留数

根据Cauchy积分定理，留数常用在以下情况中：

- 求 $\oint_{C} \frac{\cos{\pi z}}{z^3 (z - 1)^2} dz, C: |z| = 2$ 。

显然函数在圆形区域内只有两处不解析，则原积分可写成：

$$\begin{aligned}2\pi i \mathrm{Res}(\frac{\cos{\pi z}}{z^3 (z - 1)^2}, 0) + 2\pi i \mathrm{Res}(\frac{\cos{\pi z}}{z^3 (z - 1)^2}, 1)\end{aligned}$$

如果是可去或本性奇点，就展开求 $a_{-1}$ ；如果是 $m$ 阶极点，那就用公式：

$$\mathrm{Res}(\frac{f(z)}{g(z)}, z_0) = \frac{1}{(m - 1)!} f^{(m - 1)}(z) |_{z = z_0}$$

其中 $f(z)$ 是去了留数之外的函数。
