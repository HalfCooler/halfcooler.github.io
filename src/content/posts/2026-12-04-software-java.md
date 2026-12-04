---
title:     软件构造回顾
published: 2026-12-04
updated:   2026-12-04
tags:     [Java, 笔记]
category:  Post
pinned:    false
---

面向对象的软件构造，2025 年后改为软件构造，实际上教的东西并无二致，依然是一万年前的 Java 语言，依然是封装、继承和多态。

当年的软件构造博客丢失了，此处结合 2022、2024、2025 三年真题重新整理一遍，以飨后人。仅保留高频考点、易错辨析与可背诵的核心结论，讲故事留给上课听。

## 速览

1. 导论
2. 语法规范、异常与 JVM/GC
3. 类和对象
4. 继承、抽象类、接口与多态
5. 设计模式（单开专题）
6. 代码测试（白盒 / 黑盒 / 单元测试）
7. 集合框架
8. I/O 流与序列化
9. Swing、事件机制与 Lambda
10. 多线程与同步
11. 泛型与反射（单开专题）
12. 网络编程

哦对了，还有一个实验。在 2025 年及之前，实验要求使用 Swing 和老套的 MVC 来实现一个简单的飞机大战。在后续的实验中，老师们听从了学生的建议，将 J8 升级成 J11（或更高，当然你用 Java 25 也没人管你），并且用更现代的 JavaFX 来实现。

但是换成更新的框架也解决不了老套的 MVC 模式，建议有能力的选手（让 AI）写一个 MVVM（WPF），看看数据绑定的威力。（不过不算分）

普通计科专业在第二个学期还要把 PC 端的改写成 Android 端，并且要搞联机大战！建议本实验头一版就添加多人游戏这个可选功能，不仅加分而且下学期还省力。

## 1. 导论

- 面向对象 vs 面向过程：各有适用场景。面向对象适合复杂、易变的大型软件系统，强调模块化、复用与扩展；而在**对计算性能要求极高的单一场景**下，**面向过程**往往更直接、开销更低（2022 判断）。
- 面向对象三大特性（高频填空）：**封装**、**继承**、**多态**。
- Java 语言核心特征（2024 / 2025 选择）：
  - **平台无关**（Write Once, Run Anywhere，依赖字节码与 JVM）
  - **面向对象**
  - **自动垃圾回收机制（GC）**
  - 安全性、多线程、健壮性等
  - **易错点**：Java **不支持显式指针类型**（没有 C/C++ 的指针运算），只通过引用操作对象。

## 2. 语法规范、异常与 JVM / GC

### 命名规范与数据类型

Java 采用驼峰命名法（Camel Case）：类名/接口名/枚举类首字母大写（`PascalCase`），方法名和字段名首字母小写（`camelCase`），常量名和枚举项全大写加下划线（`MAX_SPEED`）。

- 基本类型 vs 包装类：
  - Java 并非绝对意义上的“一切皆对象”，它有 8 种**基本数据类型**（`byte`、`short`、`int`、`long`、`float`、`double`、`char`、`boolean`），它们**不是对象**，直接存值。
  - 每种基本类型都对应一个**包装类**（`Byte`、`Short`、`Integer`、`Long`、`Float`、`Double`、`Character`、`Boolean`），包装类才是对象；Java 会按需进行**自动装箱 / 拆箱**。
  - 泛型和集合只能存放 *引用* 类型，不能直接用基本类型（如只能写 `List<Integer>`，不能写 `List<int>`）。
- 字面量与运算：
  - 浮点字面量默认是 `double`，声明 `float` 必须加后缀 `f`/`F`（如 `3.14f`）。
  - `byte` / `short` / `char` 参与算术运算时会自动提升为 `int`。

### 数组与二维数组声明

Java 中的二维数组本质是**数组的数组**（每行长度可以不同），声明与初始化规则：

- 变量声明的方括号中**不能写长度**（`int a[10][10]` 非法）。
- `new` 分配空间时**必须指定第一维长度**，第二维可以省略（留待后续逐行分配）。

```java
int[][] a = new int[10][];
int[][] b = new int[10][5];
```

### 方法与语句

- **参数传递**：Java 中只有 *值* 传递——基本类型传递值的副本，引用类型传递引用地址的副本（因此在方法内修改对象字段对外可见，但重新给形参赋新对象不影响实参）。
- **`void` 方法与 `return`（2024 选择）**：方法没有返回值时必须声明为 `void`，但 `void` 方法中可以出现不带值的 `return;`，用于提前结束方法执行。
- **循环**：`do ... while` 至少执行一次循环体再判断条件；增强 `for-each` 循环是语法糖，底层依赖 `Iterable` / `Iterator`（遍历数组时编译为下标循环）：

```java
for (String s : list) {
    System.out.println(s);
}
```

### 异常处理

Java 的所有错误和异常并非孤立存在，而是统一继承自 **`java.lang.Throwable`** 体系：

Throwable - Error（JVM 严重错误：OutOfMemoryError、StackOverflowError）

- 用户程序无法处理，一般不捕获

Throwable - Exception（程序可处理的异常）

- RuntimeException（运行时 / 非受检异常：NullPointerException、ClassCastException、NumberFormatException）
- 编译期不强制捕获，多由代码逻辑缺陷导致
- 其他 Exception（编译时 / 受检异常：IOException、InterruptedException、ClassNotFoundException）
- 编译期强制显式处理：try-catch 捕获，或在方法声明上用 throws 向上抛出

> [!Warning] 高频辨析
>
> 1. 用户程序无法处理的 Throwable，是 **Error**。
> 2. `throws` 写在**方法声明**末尾（不是类声明），用于告知调用方该方法可能抛出哪些受检异常。

### JVM 与 GC

- JVM（Java Virtual Machine）负责加载并执行 `.class` 字节码，是实现 *Write Once, Run Anywhere* 的基础。
- GC：
  - Java 采用**隐式**内存分配与垃圾回收机制，程序员无需手动 `free` / `delete`。
  - 执行垃圾回收的线程是 JVM 自带的后台线程，为其他用户线程提供服务，属于**守护线程（Daemon Thread）**。
  - HotSpot JVM 堆采用分代模型：**新生代**（Young Generation，新对象优先分配于此）与**老年代**（Old Generation，经多次 GC 仍存活的对象晋升至此）。原本 JDK 7 及之前的方法区实现称为**永久代（PermGen）**，自 JDK 8 起已移除并改为**元空间（Metaspace）**，移至进程本地内存（Native Memory）。

## 3. 类和对象

类是对象的模板，对象是类的实例（存放在堆内存中），具有**标识**（实例身份）、**状态**（字段）和**行为**（方法）。

> [!Note] 字段与属性（Field vs Property）
> Java 语法层面没有 C# 那样的 `Property` 特性，所谓“属性”在 Java 语境下通常指通过 `getter`/`setter` 封装暴露的字段概念。

### 封装与访问权限修饰符

封装通过隐藏内部实现细节、对外暴露受控接口来保护对象状态一致性。通常将字段设为 `private`，并提供公共的 `getter` / `setter` 访问。

> 用 Emoji 直接写在 Markdown 里，我真是天才！

| 修饰符 | 同一个类 | 同一个包 | 不同包的子类 | 不同包的非子类 |
| :-: | :-: | :-: | :-: | :-: |
| `private` | ✅ | ❌ | ❌ | ❌ |
| 默认或不写 | ✅ | ✅ | ❌ | ❌ |
| `protected` | ✅ | ✅ | ✅ | ❌ |
| `public` | ✅ | ✅ | ✅ | ✅ |

> [!Warning] 包级访问权限
> 类成员的访问权限为**默认（缺省）**时，仅允许**同包**内的类访问，**不能**被其他包中的类访问（2022 判断）。

### 构造方法（构造函数）

构造方法用于在 `new` 创建对象时完成初始化：

1. 方法名必须与类名完全相同。
2. 没有返回类型，**连 `void` 都不能写**（写了 `void` 就变成普通方法了！2022 选择）。
3. **可以重载**（一个类可以有多个参数列表不同的构造方法），但**不能被继承、不能被重写**。
4. **默认构造方法规则**：若类中**未显式定义任何构造方法**，编译器会自动生成一个无参默认构造方法；一旦你手动定义了带参构造方法，编译器**不再**自动生成无参构造，需要时必须手写。

```java
public class Student {
    private String name;
    private int age;

    public Student() { }

    public Student(String name, int age) {
        this.name = name; // 用 this 区分同名字段与形参
        this.age = age;
    }

    public String getName() { return name; }
    public int getAge() { return age; }
}
```

### 静态成员与非静态成员

- `static` 修饰的字段 / 方法属于**类本身**，不依赖对象实例，在静态上下文中**不能使用 `this` 或 `super`**，也**不能直接访问非静态成员**。
- 非静态（实例）方法既可以访问静态数据成员，也可以访问非静态数据成员。
- 编译器不推荐使用实例来访问静态成员，应该用类名来访问（`ClassName.staticMember`）。

## 4. 继承、抽象类、接口与多态

### 类的继承与耦合度（基本必考）

- Java 使用 `extends` 实现类继承，类之间**只支持单继承**（一个子类只能直接继承一个父类），但支持多层继承。所有类的顶层根类都是 `java.lang.Object`。
- **私有成员不被继承**：子类不能继承父类的 `private` 字段和方法（虽然子类实例在内存中包含父类字段空间，但子类无权直接访问，需通过父类的 `protected`/`public` 方法访问）。
- **耦合度**：继承让子类强依赖父类的内部实现，会**增加**类与类之间的耦合性（父类修改可能波及子类）；降低耦合应优先使用接口抽象或对象组合（合成复用原则）。
- Java 实现“多继承”效果的两种方式：**接口**（一个类可 `implements` 多个接口）和**内部类**（在类内定义多个内部类分别 `extends` 不同父类）。

### 抽象类与接口（基本必考）

- 抽象类（`abstract class`）：
  - **不能直接 `new` 实例化**，只能被继承；
  - 可以包含 **0 个或多个**抽象方法（没有方法体，仅声明签名），也可以包含普通方法、静态方法、普通字段和**构造方法**（供子类 `super(...)` 调用初始化父类部分！）；
  - 非抽象子类必须实现父类所有抽象方法。
- **接口（`interface`）**：
  - 定义能力契约
  - 一个类可以在 `extends` 一个类的同时 `implements` 多个接口；
  - **一个接口可以 `extends` 继承多个接口**（吓哭了，这里为啥用 `extends` 呢？因为它是继承，而不是实现）
  - 字段默认且只能是 `public static final` 常量，不写也是；普通抽象方法默认 `public abstract`；Java 8+ 允许 `default` 默认方法和 `static` 静态方法，Java 9+ 允许 `private` 辅助方法。

| 比较维度 | 抽象类（`abstract class`） | 接口（`interface`） |
| :-: | :-- | :-- |
| 字段 | 无限制，可声明普通成员变量（各种访问权限）、静态变量，可拥有构造方法 | 默认且只能是 `public static final` 常量；无构造方法 |
| 方法 | 可含抽象方法、具体实例方法、静态方法；非抽象方法必须有方法体 | 默认是 `public abstract` 抽象方法；Java 8+ 支持 `default` 与 `static` 方法，Java 9+ 支持 `private` 方法 |
| 继承关系 | 类与抽象类之间**单继承**（`extends`） | 类可**多实现**接口（`implements`），接口之间可**多继承**（`extends` 多个接口） |
| 设计作用 | 描述**是不是**的共性，抽取同类事物的共享状态与默认实现，便于代码复用 | 描述**能不能**的行为规范与协议，强调功能一致性并降低耦合 |

相同点：均不能直接实例化；均可包含抽象方法；普通子类 / 实现类必须实现全部抽象方法（除非自身也是抽象类）；均支持多态与代码复用。

> [!Warning] 真题陷阱：接口常量与本类字段同名隐藏（2024 / 2025 选择 3）
>
> ```java
> public interface Face {
>     int counter = 40; // 隐式 public static final
> }
>
> public class Test implements Face {
>     private static int counter = 0; // 同名静态字段隐藏了 Face.counter
>
>     public static void main(String[] args) {
>         System.out.println(counter + 1);      // 输出 1（访问的是本类的 counter）
>         System.out.println(Face.counter + 1); // 输出 41（显式指定接口名）
>     }
> }
> ```
>
> 注意：如果 `Test` 中的 `counter` 去掉 `static`（变成实例变量），在 `static main` 中直接写 `counter` 会**编译报错**（无法从静态上下文引用非静态字段），因为本类字段已经遮蔽了接口常量。

### 方法签名、重写与重载

- **方法签名**：在 Java 规范中仅由**方法名 + 参数类型列表**组成（不包含访问修饰符、返回类型和 `throws` 子句）。
- **重写（Override，运行时多态）**：发生在父子类之间，方法签名相同，子类访问权限不能比父类更严格，建议加 `@Override` 让编译器校验。
- **重载（Overload，编译时多态）**：发生在同一个类中，方法名相同但参数列表（个数、类型或顺序）不同，与返回类型无关。

### `super` 与 `this` 的异同（必考哈哈）

| 比较维度 | `this` | `super` |
| :-: | :-- | :-- |
| **指代对象** | 当前对象的引用 | 当前对象中**父类视角**的引用（并非独立创建另一个父类对象） |
| **访问成员** | 访问本类的所有成员（字段、方法）；常用于区分同名形参与成员变量 | 访问父类的 `public` / `protected`（及同包默认）成员；子类重写同名方法后，可用 `super.method()` 调用父类版本（2022 判断 9） |
| **调用构造** | `this(...)` 调用**本类**其他构造方法 | `super(...)` 调用**父类**指定构造方法，完成父类成员初始化（2025 综合 1） |

相同点：

1. 都只能在类的**非静态**成员方法或构造方法中使用（不可用于 `static` 上下文）；
2. 在构造方法中调用 `this(...)` 或 `super(...)` 时，都**必须放在第一行**，因此二者不能同时出现；
3. 都可用于消除作用域同名冲突。

```java
public abstract class Animal {
    protected String name;

    public Animal(String name) {
        this.name = name;
    }

    public abstract void makeSound();

    public void say() {
        System.out.println(name + " is saying pheobe-jiubi.");
    }
}

public interface Flyable {
    int MAX_SPEED = 100; // 等价于 public static final int MAX_SPEED = 100;

    void fly();

    default void takeOff() {
        System.out.println("Taking off!");
    }
}

public class Bird extends Animal implements Flyable {
    public Bird(String name) {
        super(name); // 调用父类构造方法初始化 name
    }

    @Override
    public void makeSound() {
        System.out.println(super.name + " chirps.");
    }

    @Override
    public void say() {
        System.out.println(name + " is saying feibi-jiubi.");
    }
}
```

> [!Note] 序言语句
> JEP 447 开始预览这个功能，直到 Java 25（2025 Q3）才正式发布。
>
> 它允许在 `super(...)` 或 `this(...)` 调用之前使用语句，称之为 *Prologue Statements*。
>
> 但是此时实例还没构造完成，因此不能访问实例字段或调用实例方法。通常情况下，这些语句用于执行一些初始化逻辑或验证参数。

### 多态（策略模式）

同一个行为（方法调用）在不同对象上具有多种不同表现形态的能力。

运行时多态的三个必要条件：**继承（或实现接口）**、**方法重写（Override）**、**向上转型**（父类或接口引用指向子类对象，如 `Animal a = new Bird("Kiki");`）。

常见实现方式有：类的继承与方法重写；抽象类与抽象方法；接口与实现类。

多态的优势：**降低类间耦合、提高代码复用性、可替换性、可扩展性与灵活性**（调用方只需面向抽象编程，新增子类无需修改调用逻辑）。

注：*方法重载属于编译期静态多态*，答题时重点写上述运行时动态绑定。

## 5. 设计模式

考试最大头（含大量 UML 类图、代码实现与多态分析）。

篇幅限制，完整精讲请移步[设计模式](/posts/2026-12-04-design-patterns/)。

## 6. 代码测试

### 白盒测试（结构测试）

关注程序**内部逻辑与代码结构**，衡量测试充分性的指标是逻辑覆盖率。

六种常见逻辑覆盖由**弱到强**依次为：

| 强度排序 | 覆盖准则 | 核心定义 |
| :-: | :-: | :-- |
| 1（最弱） | **语句覆盖** | 保证程序中每条可执行 *语句* 至少执行一次 |
| 2 | **判定覆盖（分支覆盖）** | 保证每个判定节点的真 / 假 *分支* 结果至少各执行一次 |
| 3 | **条件覆盖** | 保证每个复合判定表达式中，每个 *简单原子条件* 的真 / 假取值至少各出现一次 |
| 4 | **判定-条件覆盖** | 同时满足判定覆盖和条件覆盖 |
| 5 | **条件组合覆盖** | 保证每个判定中所有简单条件的 *所有可能取值组合* 至少执行一次 |
| 6（最强） | **路径覆盖** | 保证程序控制流图中 *每一条可能路径* 至少执行一次 |

> [!Warning] 白盒陷阱
>
> 1. **100% 语句覆盖推不出 100% 判定覆盖**：例如单分支 `if (x > 0) { y = 1; }`，仅测 `x = 1` 就覆盖了 100% 语句，但没覆盖假分支！反之，100% 判定覆盖必蕴含 100% 语句覆盖。
> 2. **路径覆盖最强，但难以实现**：分支和循环会让路径数量指数级爆炸甚至趋于无穷。

### 黑盒测试（功能测试）

不看内部源码，只关注**输入与输出是否符合规格说明**。相对于白盒测试，黑盒测试的**代码覆盖率通常较低，对测试人员代码技术水平要求也更低**（这不是瞧不起我呢！）。

三大常见方法：**等价类划分**、**边界值分析**、**场景法**。

等价类测试与划分原则：

大背诵定义：把所有可能的输入数据划分为若干互不相交的子集（等价类），假设同一等价类中的任意输入对程序逻辑等价，因此只需从每个等价类中选取少量代表性数据作为测试用例。等价类分为**有效等价类**（合法输入）和**无效等价类**（非法输入）。

常见划分原则：

1. **按区间 / 数值范围划分**：确定 **1 个有效等价类**（区间内）和 **2 个无效等价类**（小于下界、大于上界）；
2. **按有限集合 / 枚举值划分**：若规定了 $n$ 个合法值且处理不同，可划分为 **$n$ 个有效等价类**（处理相同则 1 个）和 **1 个无效等价类**（集合之外）；
3. **按布尔条件划分**：确定 **1 个有效等价类**（满足条件）和 **1 个无效等价类**（不满足条件）；
4. **按特定规则 / 格式划分**：确定 **1 个有效等价类**（符合规则）和 **若干无效等价类**（从不同角度违反规则）。

### 单元测试

针对程序最小可测单元（单个方法或类）编写自动化验证。在 Java 中常用 **JUnit**（`@Test`、`assertEquals`、`assertTrue`、`assertThrows`）。

以 [Tenhou](https://github.com/HalfCooler/Tenhou) 项目的 `Tenhou.Server.Tests` 为例，在不启动整套服务器的前提下，直接对立直麻将的规则校验与和牌计分模块做断言：

```csharp
private static void Check(bool condition, string message)
{
    if (!condition) throw new Exception(message);
}

private static void Reject(Action action, string message)
{
    try { action(); } catch (ArgumentException) { return; }
    throw new Exception(message);
}

// 1. 异常输入校验：非法规则与赤宝牌数量应被拒绝
RiichiRuleSet rule = new();
Reject(() => rule.Normalize(new Dictionary<string, string> { ["rule"] = "unknown" }), "Unknown rules accepted");
Reject(() => rule.Normalize(new Dictionary<string, string> { ["red_count"] = "2" }), "Invalid red count accepted");

// 2. 正常逻辑断言：亲家 5 番 30 符荣和（满贯）= 12000 点
HandValue dealer = HandEvaluator.Payments(5, 30, true, false);
Check(dealer.Main == 12000 && dealer.Level == 1, "Mangan payment");

// 3. 特殊牌型断言：七对子判和与计番（固定 25 符）
int[] pairs = [0, 1, 8, 9, 36, 37, 44, 45, 72, 73, 80, 81, 124, 125];
Check(HandEvaluator.Complete(HandEvaluator.Counts(pairs)), "Seven pairs rejected");
HandValue seven = HandEvaluator.Evaluate(pairs, [], 125, new RiichiOptions(), new WinContext { Tsumo = true });
Check(seven.Fu == 25 && seven.Yaku.Contains(22), "Seven pairs scoring");
```

虽然是 C#，但思路与 JUnit 完全一致：`Check` 对应 `assertTrue` / `assertEquals`，`Reject` 对应 `assertThrows`，分别隔离验证正常逻辑与边界异常。

## 7. 集合框架

先讲集合再讲泛型，简直不是人。

### 集合与数组的差别

| 比较维度 | 数组（Array） | 集合（Collection / Map） |
| :-: | :-- | :-- |
| 长度 | **定长**，创建后容量不可变 | **动态可变**，自动扩容 |
| 存储类型 | 既可存**基本类型**，也可存**引用类型** | 只能存**引用类型**（基本类型需装箱为包装类） |
| 功能与结构 | 单一线性结构，功能简单但内存紧凑、随机访问性能极高 | 提供列表、集合、队列、映射等多种结构与丰富操作，支持迭代器遍历 |

### 集合体系全景

Java 集合框架由**两个相互独立的根接口**构成。

1. `Collection<E>`（单列集合，继承 `Iterable<E>`，支持 for-each）
    - `List<E>`（有序、可重复、有索引）
        - `ArrayList`（动态数组，非线程安全）
        - `LinkedList`（双向链表，非线程安全）
    - `Set<E>`（真正意义上的数学集合，不可重复）
        - `HashSet`（哈希表：无序、不重复、非线程安全，可用 for-each 迭代）
        - `LinkedHashSet`（维护插入顺序）
        - `TreeSet`（红黑树：按大小排序）
    - `Queue<E>` / `Deque<E>`（队列 / 双端队列）
2. `Map<K, V>`（双列键值对集合，与 `Collection` 并列，**不实现 `Collection`**！）
    - `HashMap`（哈希表：键唯一、无序、允许 1 个 `null` 键和多个 `null` 值、非线程安全）
    - `LinkedHashMap`（维护插入/访问顺序）
    - `TreeMap`（红黑树：按键排序）

> [!Warning] 高频答题陷阱
>
> 1. 哪个类没有实现 `Collection` 接口？是 `HashMap`。
> 2. `HashSet` 特点：元素**无序、不可重复、非线程安全**；因为实现了 `Iterable`，**支持 `for-each` 迭代**。
> 3. 泛型和原始类型：
>    - `List<String> list = new ArrayList<>(); list.add(100);` **编译错误**；
>    - `LinkedList list = new LinkedList(); list.add(true); list.add("red"); list.add(100);` 原始类型不检查泛型，自动装箱成 `Object` 放入，**正常输出 `list.size()` 为 `3`**。

### ArrayList 与 LinkedList 的异同（又是必考）

| 比较维度 | `ArrayList` | `LinkedList` |
| :-: | :-- | :-- |
| 底层结构 | 可动态扩容的**数组**（连续内存） | **双向链表**（离散节点，额外存前后指针） |
| 按索引查询/修改 | $O(1)$ 随机访问，**极快** | $O(n)$ 需顺链遍历，**慢** |
| 插入 / 删除 | 末尾增删均摊 $O(1)$；中间则需要 $O(n)$ | 已知节点位置（或头尾操作）仅改指针 $O(1)$；按索引定位仍需 $O(n)$ |
| 遍历注意点 | 下标 `for` 与 for-each 均为 $O(n)$ | 务必用 for-each / 迭代器（$O(n)$）；用下标 `get(i)` 遍历会退化成 $O(n^2)$！ |
| 适用场景 | **频繁随机读取 / 修改**，或主要在**列表末尾**增删元素 | **频繁在头部 / 尾部或指定迭代器位置插入、删除**，或用作队列 / 双端队列 |

## 8. I/O 流与序列化

流（Stream）是数据传输的抽象，按方向分为**输入流**（读）和**输出流**（写），按处理单元分为**字节流**（处理二进制数据）和**字符流**（处理纯文本数据）。

### 四大抽象基类

| 分类 | 输入（读） | 输出（写） | 典型文件实现类 | 适用数据 |
| :-: | :-: | :-: | :-- | :-- |
| **字节流** | `InputStream` | `OutputStream` | `FileInputStream` / `FileOutputStream` | 二进制文件（图片、音视频、压缩包、**Word 文档**）及网络通信 |
| **字符流** | `Reader` | `Writer` | `FileReader` / `FileWriter`、`BufferedReader` / `BufferedWriter` | 纯文本文件（`.txt`、`.java`、`.csv`） |

> [!Warning] 高频易错点
>
> 1. **读写 Word 文档（`.doc`/`.docx`）应使用什么流？** 用**字节流**！Word 文档包含二进制格式 / 压缩包结构，用字符流会导致数据损坏或乱码。
> 2. **不存在叫 `BufferStream` 的抽象基类**：四大抽象流根节点只有 `InputStream`、`OutputStream`、`Reader`、`Writer`（缓冲流是它们的装饰器子类，如 `BufferedInputStream`、`BufferedReader`）。
> 3. **使用场景不仅限于文件**：Java I/O 流广泛用于控制台、**文件**和**网络 Socket 通信**。
> 4. **资源释放**：流涉及系统句柄，使用完后必须调用 `close()`（推荐使用 Java 7+ 的 `try-with-resources` 自动关闭）。

### 字符流读写示例

注意：`Reader` / `FileReader` 本身**没有** `readLine()` 方法，按行读取需要用 `BufferedReader` 包装：

```java
// try-with-resources 自动关闭流，避免资源泄漏
try (BufferedReader reader = new BufferedReader(new FileReader("input.txt"));
     BufferedWriter writer = new BufferedWriter(new FileWriter("output.txt"))) {
    String line;
    while ((line = reader.readLine()) != null) {
        writer.write(line);
        writer.newLine();
    }
} catch (IOException e) {
    e.printStackTrace();
}
```

### 对象序列化

将内存中的 Java 对象转换为**字节序列**，以便持久化到文件或通过网络传输；反向过程称为**反序列化**。

实现方式：让类实现标记接口 `java.io.Serializable`，配合 `ObjectOutputStream` / `ObjectInputStream` 进行读写。

不需要序列化的敏感字段可用 `transient` 修饰；JSON 文本序列化则由第三方库如 Jackson / Gson 完成，与 Java 原生二进制序列化概念不同。

## 9. Swing、事件机制与 Lambda

> [!Note] AWT、Swing 与 JavaFX
>
> - AWT（`java.awt`）依赖本地操作系统窗口组件（重量级）。
> - Swing（`javax.swing`）是 AWT 的轻量化替代，其大部分组件由**纯 Java 代码绘制**，不依赖本地平台组件），跨平台外观一致。
> - JavaFX 是 Swing 的现代继任者（自 JDK 11 起从标准 JDK 中拆分为独立模块）。

### 顶层容器、中间容器与组件（三年全考！）

| 类别 | 常见类 | 核心特点与考点 |
| :-: | :-- | :-- |
| **顶层容器（重量级容器）** | `JFrame`、`JDialog`、`JApplet` | GUI 的根窗口，依赖本地窗口系统；**不能放在其他容器里面** |
| **中间容器（轻量级容器）** | `JPanel`、`JScrollPane` | 本身也是组件（继承自 `JComponent`），用于组织和嵌套布局；**不能直接作为顶层窗口独立显示**，必须放进顶层容器中 |
| **基本组件** | `JButton`、`JLabel`、`JTextField` | 独立控制元素，需放入容器才能显示；Swing 中**大部分组件**继承自 `JComponent`（顶层容器除外）。 |

常用布局管理器：`FlowLayout`（流式）、`BorderLayout`（东南西北中）、`GridLayout`（网格）等。

### Swing 与 MVC 的联系（2022 简答 5、2024 / 2025 填空）

- MVC 包含 **模型（Model）**、**视图（View）**、**控制器（Controller）** 三部分（详见[设计模式](/posts/2026-12-04-design-patterns/#模型-视图-控制器模式mvc)）。
- **模型与视图之间通过观察者模式（Observer）交互**：模型数据改变时自动通知视图刷新。
- Swing 采用了改进版 MVC（**Model-Delegate** 架构）：每个控件绑定独立的数据模型（如 `ButtonModel`、`TableModel`），而 View（绘制外观）与 Controller（响应输入事件）合并由组件的 UI 委托与事件监听器协同完成。

### 事件处理机制（2022 填空 6）

Java 的 GUI 事件处理基于委托事件模型，包含**三部分**：

1. **事件源（Event Source）**：产生事件的组件（如按钮 `JButton`）。
2. **事件对象（Event）**：封装事件信息的对象（如 `ActionEvent`、`MouseEvent`）。
3. **事件监听器（Event Listener）**：注册在事件源上、负责响应事件的接口实现（如 `ActionListener`）。

### Lambda、回调与闭包

Java 8 引入的 Lambda 表达式用于简化**函数式接口**（仅含一个抽象方法的接口）的实现，常用于集合遍历与事件监听：

```java
List<String> list = Arrays.asList("A", "B", "C");
list.forEach(item -> System.out.println(item)); // Iterable.forEach(Consumer<? super T>)

// 若后续需要移除事件监听器，必须保留对同一监听器实例的引用：
JButton button = new JButton("Click Me");
ActionListener listener = e -> System.out.println("Button clicked!");
button.addActionListener(listener);
// 需要取消监听时传入同一个引用：
button.removeActionListener(listener);
```

> [!Note] 为什么直接再写一遍 Lambda 删不掉监听器？
> `removeActionListener` 通过对象引用比较（`==`）查找监听器。如果你把 Lambda 匿名传进去两次，两次生成的 `ActionListener` 引用并不保证相同（且无法定位到之前注册的那个），所以只要把 Lambda **保存到变量 `listener`** 中即可正常移除。

- **回调（Callback）**：把**函数本身**（在 Java 中通过函数式接口实现或 Lambda 传递）作为参数传给另一个方法，由被调用方在合适的时机反向调用它（不是传“函数的返回值”！）。
- **闭包（Closure）**：Lambda 或内部类**捕获并持有其外部词法作用域中的局部变量**（Java 要求被捕获的局部变量必须是 `final` 或事实不可变 effectively final）：

```java
void cook(String foodName, Consumer<String> callback) {
    System.out.println("Cooking " + foodName + "...");
    callback.accept(foodName);
}

String prefix = "[出餐通知] "; // 外部作用域局部变量
// food 是 Lambda 自己的形参；捕获了外部变量 prefix，这才是闭包！
cook("Pizza", food -> System.out.println(prefix + food + " is ready!"));
```

## 10. 多线程与同步

一个**进程**可以包含多个**线程**，同进程内的线程共享堆内存和方法区，各自拥有独立的虚拟机栈和程序计数器。

### 创建线程与启动

1. 启动线程必须调用 `start()`，而不是 `run()`：
   - `t.start()` 会通知 JVM 创建新线程并由新线程异步执行 `run()`；
   - 直接调用 `t.run()` 只是普通同步方法调用，**不会**开启新线程。
2. 实现 `Runnable` 相比继承 `Thread` 的优势（高频简答）：
   - **避免单继承限制**：Java 类只能单继承，实现 `Runnable` 后该类仍可继承其他父类；
   - **任务与线程解耦、便于资源共享**：`Runnable` 表示“任务”，`Thread` 表示“执行者”，同一个 `Runnable` 实例可传给多个 `Thread` 共享数据；
   - **契合线程池与并发框架**：`ExecutorService` 等现代并发 API 均基于 `Runnable` / `Callable`。
3. **`Callable<V>` vs `Runnable`**：`Callable` 的 `call()` **有返回值**且允许抛出受检异常（配合 `FutureTask` 或线程池获取结果）；`Runnable` 的 `run()` 无返回值、不能扔出受检异常。

### 线程控制与常见考点

- `join()` 的作用：在当前线程中调用 `t.join()`，当前线程会**阻塞等待**，直到线程 `t` 执行完毕才继续往下执行：

```java
Thread t = new Thread(() -> {
    try {
        Thread.sleep(2000);
    } catch (InterruptedException e) {
        throw new RuntimeException(e);
    }
    System.out.print("2");
});
t.start();
t.join();                 // main 线程等待 t 跑完
System.out.print("1");    // 一定先打印 2，再打印 1。结果恒为 21
```

- `wait()` / `notify()` / `notifyAll()` 是 `Object` 类的方法，**必须放在 `synchronized` 同步块或同步方法中**（调用线程必须持有该对象的监视器锁，否则抛出 `IllegalMonitorStateException`），调用 `wait()` 会**释放锁**。
  - `Thread.sleep()` 是 `Thread` 的静态方法，不需要锁，睡眠期间**不会释放已持有的锁**。

- **冷门但考过的三个结论**：
  1. 线程中断**不能**单靠 `interrupt()` 直接强行杀掉线程：`interrupt()` 仅置位中断标志（或在 `sleep` / `wait` / `join` 时触发 `InterruptedException`），需要线程内部主动响应并退出；
  2. **优先级高的线程不一定比优先级低的线程先执行**（优先级仅是给操作系统调度器的提示）；
  3. **守护线程（Daemon Thread）**在所有非守护用户线程结束后自动终止，典型代表包括 **GC 线程**与守护模式下的**计时器线程**（如 `new Timer(true)`）。

### 同步与死锁

```java
public class DeadlockDemo {
    private static final Object lockA = new Object();
    private static final Object lockB = new Object();

    public static void main(String[] args) {
        Thread t1 = new Thread(() -> {
            synchronized (lockA) {
                sleep(100);
                synchronized (lockB) { /* ... */ }
            }
        });
        Thread t2 = new Thread(() -> {
            synchronized (lockB) {
                sleep(100);
                synchronized (lockA) { /* ... */ }
            }
        });
        t1.start();
        t2.start();
    }

    private static void sleep(long ms) {
        try { Thread.sleep(ms); } catch (InterruptedException ignored) {}
    }
}
```

- **问题**：产生**死锁（Deadlock）**，程序不会报错崩溃，而是永久挂起。
- **产生原因**：线程 `t1` 持有 `lockA` 并请求 `lockB`，同时线程 `t2` 持有 `lockB` 并请求 `lockA`，二者循环等待对方释放锁（满足互斥、占有并等待、不可剥夺、循环等待四个必要条件）。
- **解决方法**：**统一加锁顺序**（所有线程都严格按先 `lockA` 后 `lockB` 的顺序加锁）；或改用 `ReentrantLock.tryLock(timeout)` 设置获取锁超时，避免无限期阻塞。

> [!Tip] 缓冲池同步与 while、wait
> 考查生产者-消费者缓冲池（为什么同步、`this` 指代什么、`while` 改 `if` 后果），完整代码与解析见[设计模式 · 生产者-消费者模式](/posts/2026-12-04-design-patterns/#生产者-消费者模式)。

### 线程池

线程池通过预先创建并复用工作线程，避免频繁创建和销毁线程的开销，并可控制最大并发数、统一管理任务队列（如 `ExecutorService` / `ThreadPoolExecutor`）。

## 11. 泛型与反射

本章涉及 Java 的类型擦除、通配符 `extends` / `super`、以及反射破坏单例。

完整精讲及 Java / Kotlin / C# 对比请移步[泛型与反射](/posts/2026-12-04-generics-reflection/)。

## 12. 网络编程

- **协议层次**：使用 Java 编写的网络通信程序一般位于 TCP/IP（或 OSI）模型的**应用层**。
- **Socket 与字节流**：
  - **Socket（套接字）**是网络通信的端点（由 IP 地址 + 端口号标识），屏蔽底层传输细节；
  - TCP/IP 是最常用的网络协议，Java 中的 Socket 允许两台计算机之间基于**字节流**（`getInputStream()` / `getOutputStream()`）进行可靠通信，I/O 流同样适用于网络通信（2024 判断 10）。

```java
// 极简 TCP 服务端与客户端骨架
// 服务端：监听端口并接受连接
try (ServerSocket server = new ServerSocket(8080);
     Socket client = server.accept();
     InputStream in = client.getInputStream()) {
    byte[] buf = new byte[1024];
    int len = in.read(buf);
    System.out.println(new String(buf, 0, len, StandardCharsets.UTF_8));
}

// 客户端：发起连接并发送字节流
try (Socket socket = new Socket("127.0.0.1", 8080);
     OutputStream out = socket.getOutputStream()) {
    out.write("Hello Server".getBytes(StandardCharsets.UTF_8));
}
```
