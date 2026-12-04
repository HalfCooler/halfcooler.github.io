---
title:     设计模式
published: 2026-12-04
updated:   2026-12-04
tags:     [Java, 笔记]
category:  Post
pinned:    false
---

设计模式是本课程期末考试的绝对大头（历年占分 30~40 分，综合题清一色围绕设计模式展开）。本文结合 2022、2024、2025 三年真题，写一些高频考点、标准代码、UML 类图与压轴问答。

## 导论：目的、分类与七大原则

### 目的与分类

- 采用设计模式的目的：**复用成功的设计和体系结构**（不是为了减少实例数量，也不是为了保证运行速度最优）。
- 按目的划分为三大类：
  1. 创建型模式（Creational）：关注对象的创建过程，如 **单例模式、工厂方法模式、抽象工厂模式**。（注意：**简单工厂不属于 GoF 23 种经典设计模式**）
  2. 结构型模式（Structural）**：关注类与对象的组合结构，如适配器、装饰器、代理、外观模式等。
  3. 行为型模式（Behavioral）：关注对象之间的职责分配与通信，如 **策略模式、观察者模式、模板方法模式、迭代器模式**。

### 面向对象七大设计原则

这几个原则虽然像背书，但既考判断题，也能大幅提升代码审美：

1. **单一职责原则（SRP）**：一个类只负责一件事（仅有一个引起它变化的原因）。
   - *一个类承担的职责越多，越容易复用。* **错！** 职责越多耦合越重，越难复用。
2. **开闭原则（OCP）**：对扩展开放，对修改封闭（新增需求时通过扩展新类实现，而不修改原有稳定代码）。
3. **里氏替换原则（LSP）**：子类对象必须能够替换父类对象出现，且不破坏程序原有正确性。
4. **依赖倒转原则（DIP）**：高层模块不应依赖低层模块，二者都应依赖抽象；面向接口编程，而非面向实现编程。
5. **合成复用原则（CARP）**：尽量使用对象组合 / 聚合（黑盒复用），而不是类继承（白盒复用）来达到复用目的。
   - *继承降低了类的耦合性。* **错！**
6. **接口隔离原则（ISP）**：使用多个专门的小接口，而不使用臃肿的单一总接口。
7. **迪米特法则（LoD / 最少知识原则）**：一个对象应当对其他对象有最少的了解，只与直接朋友通信。

## 单例模式

分类：创建型。

目的：保证一个类在全局仅有一个实例，并提供一个全局统一的访问入口。

### 饿汉式

常考手写饿汉式代码。类加载时即创建唯一实例，需包含**私有静态实例字段 + 私有构造方法 + 公共静态获取方法**：

```java
public class Singleton {
    // 1. 类加载时立即初始化唯一实例
    private static final Singleton instance = new Singleton();

    // 2. 构造方法私有化，禁止外部直接 new
    private Singleton() {
        // 抵御反射破坏：若实例已存在则直接抛异常
        if (instance != null) {
            throw new RuntimeException("No reflection allowed.");
        }
    }

    // 3. 提供全局访问入口
    public static Singleton getInstance() {
        return instance;
    }
}
```

- **优点**：实现简单；在类加载阶段完成实例化，**天然线程安全**；获取实例无需加锁，执行效率高。
- **缺点**：**不支持延迟加载**——即使程序全程未使用该实例也会占用内存，可能造成资源浪费；也无法根据运行时参数动态初始化。

### 懒汉式与线程安全改进

首次调用 `getInstance()` 时才创建（延迟加载）。最简单的 `if (instance == null) instance = new Singleton();` 在多线程下**不安全**，工程中常用**双重检查锁定（DCL + `volatile`）**或**静态内部类**：

```java
public class LazySingleton {
    // volatile 禁止指令重排序，防止其他线程拿到尚未初始化完成的半成品对象
    private static volatile LazySingleton instance;

    private LazySingleton() {}

    public static LazySingleton getInstance() {
        if (instance == null) {                     // 第一次检查：避免每次调用都加锁
            synchronized (LazySingleton.class) {
                if (instance == null) {             // 第二次检查：确保只初始化一次
                    instance = new LazySingleton();
                }
            }
        }
        return instance;
    }
}
```

## 工厂模式

**分类**：创建型｜**真题频率**：2022 简答 4、2024 综合 1、2024 / 2025 判断。

核心思想：将**对象的创建与使用解耦**，客户端面向抽象产品编程，无需关心具体 `new` 过程。

### 三种工厂形态对比

| 形态 | 是否属 GoF 23 种模式 | 核心机制 | 开闭原则（新增产品时） |
| :-: | :-: | :-- | :-- |
| **简单工厂** | 不 | 单一工厂类的静态方法根据参数分支（`if` / `switch`）创建所有产品 | **违反**：必须修改工厂类的分支判断代码 |
| **工厂方法** | 创建型 | 定义抽象工厂接口，将产品创建延迟到各个具体工厂子类（一对一） | **符合**：只需新增具体产品类 + 对应工厂子类，无需改动旧代码 |
| **抽象工厂** | 创建型 | 一个工厂接口负责创建**一整族相关产品**（如同一品牌的显卡 + 主板） | 扩展新产品族符合，扩展新产品等级需改接口 |

### 简单工厂示例

```java
public interface RTX { }
public class RTX5090D implements RTX { }
public class RTX4080 implements RTX { }

public class RTXFactory {
    public enum RTXType { RTX5090D, RTX4080 }

    public static RTX createRTX(RTXType type) {
        return switch (type) {
            case RTX5090D -> new RTX5090D();
            case RTX4080  -> new RTX4080();
        };
    }
}
```

### 工厂方法模式（譬如造车）

符合开闭原则，扩展性好：新增车型只需扩展新的汽车类与对应工厂子类，不修改原有代码；
封装创建细节，降低耦合：客户端仅依赖 `CarFactory` 与 `Car` 接口，无需关心具体对象的初始化过程。

缺点也很明显。每新增一种具体产品，就要成对增加一个具体产品类和一个具体工厂类，产品种类过多时会**导致类数量爆炸**，增加系统复杂度与维护成本。

汽车制造系统 UML 类图：

```mermaid
classDiagram
    class Car {
        <<interface>>
        +drive() void
    }
    class Sedan {
        +drive() void
    }
    class SUV {
        +drive() void
    }
    class SportsCar {
        +drive() void
    }

    class CarFactory {
        <<interface>>
        +createCar() Car
    }
    class SedanFactory {
        +createCar() Car
    }
    class SUVFactory {
        +createCar() Car
    }
    class SportsCarFactory {
        +createCar() Car
    }

    Car <|.. Sedan
    Car <|.. SUV
    Car <|.. SportsCar

    CarFactory <|.. SedanFactory
    CarFactory <|.. SUVFactory
    CarFactory <|.. SportsCarFactory

    SedanFactory ..> Sedan : creates
    SUVFactory ..> SUV : creates
    SportsCarFactory ..> SportsCar : creates
```

## 策略模式

**分类**：行为型。

### 目的与角色

目的：定义一系列算法（策略），将每个算法独立封装起来，并使它们可以**相互替换**，让算法的变化独立于使用算法的客户（消除臃肿的 `if-else` / `switch-case` 条件分支，实现算法可插拔）。
三个核心角色：

1. **抽象策略角色（Strategy）**：定义所有具体策略的公共接口；
2. **具体策略角色（ConcreteStrategy）**：实现抽象策略接口的具体算法类；
3. **环境角色（Context）**：持有抽象策略接口的引用，向客户端提供统一调用入口。

### 标准代码：快递运费

```java
// 1. 抽象策略角色
public interface Strategy {
    double computing(double originalPrice);
}

// 2. 具体策略角色
public class BzStrategy implements Strategy {
    @Override
    public double computing(double originalPrice) {
        return Math.max(10.0, originalPrice * 0.05); // 5%，最低 10 元
    }
}

public class KdStrategy implements Strategy {
    @Override
    public double computing(double originalPrice) {
        return 5.0 + originalPrice * 0.08;           // 基础 5 元 + 8%
    }
}

public class TkStrategy implements Strategy {
    @Override
    public double computing(double originalPrice) {
        return 50.0;                                 // 固定 50 元
    }
}

// 3. 环境角色
public class Context {
    private Strategy strategy;

    public Context(Strategy strategy) {
        this.strategy = strategy;
    }

    public double executeStrategy(double originalPrice) {
        return strategy.computing(originalPrice);
    }
}
```

### UML 类图

```mermaid
classDiagram
    class Strategy {
        <<interface>>
        +computing(double originalPrice) double
    }
    class BzStrategy {
        +computing(double originalPrice) double
    }
    class KdStrategy {
        +computing(double originalPrice) double
    }
    class TkStrategy {
        +computing(double originalPrice) double
    }
    class Context {
        -strategy: Strategy
        +Context(Strategy strategy)
        +executeStrategy(double originalPrice) double
    }

    Strategy <|.. BzStrategy
    Strategy <|.. KdStrategy
    Strategy <|.. TkStrategy
    Context o--> Strategy
```

> [!Tip] 策略模式中哪些地方使用了多态？
>
> 1. **接口实现与方法重写**：`BzStrategy`、`KdStrategy`、`TkStrategy` 均实现了同一个 `Strategy` 接口并重写 `computing(...)` 方法；
> 2. **向上转型**：`Context` 持有的字段类型为抽象接口 `Strategy`，构造时通过 `new Context(new BzStrategy())` 将具体子类对象赋给父类/接口引用；
> 3. **动态绑定（运行时多态）**：执行 `strategy.computing(originalPrice)` 时，JVM 根据运行时 `strategy` 实际指向的具体策略对象动态决定调用哪个子类的计算方法，使策略对象可在运行时无缝替换。

## 模板方法模式

**分类**：行为型。

### 定义与核心机制

在抽象父类中定义一个操作中的**算法骨架（模板方法）**，而将某些可变步骤的实现延迟到子类中，使子类可以在**不改变算法整体结构**的前提下，重新定义该算法的特定步骤。

联系多态的实现原理：抽象父类定义 `final` 模板方法（按固定顺序编排通用步骤与抽象步骤），具体子类继承父类并重写其中的抽象方法；运行时通过父类引用指向不同的具体子类对象，调用模板方法时经**动态绑定**自动执行对应子类的差异化步骤，实现不同类型数据的统一处理。

1. 封装不变部分、扩展可变部分，将公共流程提取到超类，**消除子类重复代码，提高复用性**；
2. 父类控制顶层流程、子类负责细节实现（好莱坞原则），新增数据类型时只需增加新子类，**符合开闭原则**。

### 代码示例 UML 类图

```java
public abstract class AbstractClass {
    // 模板方法：用 final 修饰防止子类破坏算法骨架
    public final void templateMethod() {
        loadData();
        validateData();
        convertFormat();
        writeData();
    }

    // 可变步骤：交由子类实现
    protected abstract void loadData();
    protected abstract void convertFormat();

    // 通用步骤：父类统一实现
    protected void validateData() {
        System.out.println("校验数据完整度");
    }

    protected void writeData() {
        System.out.println("写入数据库");
    }
}

public class ConcreteClass extends AbstractClass {
    @Override
    protected void loadData() {
        System.out.println("加载特定数据源");
    }

    @Override
    protected void convertFormat() {
        System.out.println("转换特定数据格式");
    }
}
```

```mermaid
classDiagram
    class AbstractClass {
        <<abstract>>
        +templateMethod() void
        #loadData()* void
        #validateData() void
        #convertFormat()* void
        #writeData() void
    }
    class ConcreteClass {
        #loadData() void
        #convertFormat() void
    }

    AbstractClass <|-- ConcreteClass
```

---

## 观察者模式

分类：行为型。

### 定义与优缺点

定义：定义对象之间的一种**一对多**依赖关系，每当目标对象（Subject）的状态发生改变时，所有依赖于它的观察者对象（Observer）都会自动收到通知并更新。

优点：

1. 实现表示层与数据逻辑层的分离（MVC 中 Model 与 View 即通过观察者模式交互）；
2. 在观察目标和观察者之间建立**抽象耦合**，降低依赖；
3. 支持**广播通信**，简化一对多系统设计；
4. **符合开闭原则**：新增具体观察者（如新智能设备）无需修改原有目标代码。

缺点：

1. 观察者数量过多时，逐一通知会**耗时**，影响性能；
2. 若目标与观察者之间存在**循环依赖**，可能导致循环调用甚至系统崩溃；
3. 观察者通常只知道目标“发生了变化”，不知道“如何变化”；
4. 若观察者忘记取消订阅，目标长期持有其引用可能引发**内存泄漏**。

### 智能家居系统 UML 类图

传感器（`Sensor`）检测到温度升高时，自动通知空调（`AirConditioner`）开启、窗帘（`Curtain`）闭合，同时支持扩展新设备：

```mermaid
classDiagram
    class Subject {
        <<abstract>>
        #observers: List~Observer~
        +attach(Observer o) void
        +detach(Observer o) void
        +notifyObservers() void
    }
    class Sensor {
        -temperature: double
        +setTemperature(double temp) void
        +getTemperature() double
    }
    class Observer {
        <<interface>>
        +update(double temperature) void
    }
    class AirConditioner {
        +update(double temperature) void
    }
    class Curtain {
        +update(double temperature) void
    }

    Subject <|-- Sensor
    Subject o--> Observer
    Observer <|.. AirConditioner
    Observer <|.. Curtain
```

---

## 迭代器模式

分类：行为型。

目的：提供一种统一的方法**顺序访问**聚合对象中的各个元素，而又**不暴露其内部底层结构**（解耦遍历算法与数据结构）。

*迭代器模式的目的是为了提高集合的存储效率。* **错！**它的核心价值是统一遍历接口与封装内部表示，与存储效率无关。

Java 中的体现：集合实现 `Iterable<E>` 接口返回 `Iterator<E>`（核心方法 `hasNext()`、`next()`、`remove()`），从而统一支持 `for-each` 语法糖。

## 数据访问对象模式（DAO）

目的：**隔离数据访问层与业务逻辑层**，把低级的数据持久化操作（数据库、文件、网络 CRUD）从高层业务服务中分离出来。更换底层存储介质时，业务层代码无需修改。

```java
public interface LogDao {
    void save(String data);
}

public class FileLogDao implements LogDao {
    @Override
    public void save(String data) {
        // 保存到本地文件
    }
}

public class MySqlLogDao implements LogDao {
    @Override
    public void save(String data) {
        // 保存到 MySQL 数据库
    }
}

// 业务层仅依赖抽象 DAO 接口
LogDao dao = new FileLogDao();
dao.save("game started");
```

---

## 模型-视图-控制器模式（MVC）

MVC 将交互式应用划分为三层：

- **模型（Model）**：封装核心数据与业务逻辑。
- **视图（View）**：负责界面展示与渲染数据。
- **控制器（Controller）**：接收用户输入，协调调用 Model 更新状态并驱动 View 刷新。

必考关联点：

1. **Model 与 View 之间通过观察者模式交互**：Model 状态改变时，自动通知注册的 View 更新（2025 填空 3）。
2. **Swing 与 MVC 的联系**：Swing 采用了简化版 MVC（Model-Delegate），组件内部持有数据模型（如 `ButtonModel`、`TableModel`），View（绘制）和 Controller（事件响应）由组件自身的 UI 委托和事件监听器共同承担。

> [!Note] 拓展：MVVM 模式
> MVVM（Model-View-ViewModel，如 WPF）通过**双向数据绑定**与命令绑定自动同步 View 与 ViewModel，省去了 MVC 中大量手写胶水代码；但缺点是隐式绑定链较长，排错时常难以一眼追踪数据是在哪里被改动的。

---

## 生产者-消费者模式

分类：并发设计模式。

核心思想：在生产者和消费者之间引入**共享缓冲区（Buffer）**，生产者只管往缓冲区放数据，消费者只管从缓冲区取数据。

### 考试必考版：`synchronized` + `while` + `wait()` / `notifyAll()`

吓哭了，全是代码，全是 UMl 图，看着头大。你看着头大，我写着头大。

```java
public class Buffer {
    private final List<Integer> list = new ArrayList<>();
    private static final int MAX = 10;

    public void put(int value) throws InterruptedException {
        synchronized (this) {                 // (A) 锁定当前 Buffer 实例
            while (list.size() == MAX) {      // (B) 必须用 while，不能用 if！
                wait();                       // 释放锁并进入等待队列
            }
            list.add(value);
            notifyAll();                      // 唤醒等待中的消费者 / 生产者
        }
    }

    public Integer take() throws InterruptedException {
        synchronized (this) {
            while (list.isEmpty()) {
                wait();
            }
            Integer item = list.remove(0);
            notifyAll();
            return item;
        }
    }
}
```

> [!Warning] 真题四连问
>
> 1. **缓冲池为什么必须同步？**
>    多线程并发读写共享 `ArrayList` 会产生竞态条件，必须通过同步保证**缓冲区数据的一致性与线程安全**。
> 2. **注释 `(A)` 中，`synchronized (this)` 的 `this` 指代什么？**
>    指代**当前 `Buffer` 类的实例对象**（所有共享同一缓冲区的线程以它作为监视器锁）。
> 3. **注释 `(B)` 中，如果把 `while` 改为 `if`，会产生什么后果？**
>    - **无法防止虚假唤醒（Spurious Wakeup）**：线程可能在条件未满足时被意外唤醒；
>    - **多生产者/多消费者竞态破坏容量约束**：当多个生产者同时被 `notifyAll()` 唤醒时，第一个抢到锁的线程插入元素后缓冲区可能再次变满；若用 `if`，后续抢到锁的线程不会重新检查 `list.size() == MAX` 而直接执行 `list.add(value)`，导致元素数量突破 `MAX` 上限（消费端用 `if` 甚至会直接抛出越界异常），引发数据不一致。使用 `while` 可确保线程被唤醒后**重新校验条件**。
> 4. **生产者-消费者模式的优点有哪些？**
>    - **解耦**：生产者与消费者不直接依赖彼此，仅面向缓冲区交互；
>    - **平衡速度差异（削峰填谷）**：缓冲区吸收生产与消费速率波动；
>    - **异步支持高并发**：可分别独立扩展生产者与消费者的线程数量，提升整体吞吐量。

### BlockingQueue 工程最佳实践

工程中不需要自己手写 `wait`/`notifyAll`，直接使用 `java.util.concurrent.BlockingQueue`（如 `ArrayBlockingQueue`），内部已由 `ReentrantLock` + `Condition` 保证线程安全与阻塞唤醒：

```java
BlockingQueue<Integer> queue = new ArrayBlockingQueue<>(10);

// 生产者线程：队列满时自动阻塞
Runnable producer = () -> {
    try {
        for (int i = 0; i < 20; i++) {
            queue.put(i);
        }
    } catch (InterruptedException e) {
        Thread.currentThread().interrupt();
    }
};

// 消费者线程：队列空时自动阻塞
Runnable consumer = () -> {
    try {
        while (true) {
            Integer item = queue.take();
            System.out.println("Consumed: " + item);
        }
    } catch (InterruptedException e) {
        Thread.currentThread().interrupt();
    }
};
```
