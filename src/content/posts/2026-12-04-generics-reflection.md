---
title:     泛型与反射
published: 2026-12-04
updated:   2026-12-04
tags:     [Java, .NET, 笔记]
category:  Post
pinned:    false
---

本章涵盖课程中两块考点：**泛型（类型擦除与通配符）** 和 **反射（破坏单例的三行必背填空）**，虽然不难，但需要理解，并横向对比 Java、Kotlin 与 .NET (C#) 的泛型机制。

## 泛型（Generics）

泛型将**类型参数化**，既让一套代码复用于多种类型，又能在**编译期**捕获类型错误、省去大量手动强转。

### 编译期检查与类型擦除（Type Erasure）

Java 泛型是在 JDK 5 引入的。为了向后兼容旧版 JVM 字节码，Java 采用了**伪泛型 / 类型擦除**机制：泛型类型参数只在编译期生效，编译为 `.class` 字节码后会被擦除为**原始类型**（无界时擦除为 `Object`，有上界 `<T extends Number>` 时擦除为 `Number`），编译器只在读取处按需自动插入 `checkcast` 强转指令。

```java
List<String> list = new ArrayList<>();
list.add("Hello");
// list.add(100); // 编译错误：编译期拦截非法类型

// 直接强转 (ArrayList<Integer>) list 会编译报错（不兼容类型），
// 但借助原始类型（Raw Type）可以绕过编译期泛型检查（仅报 unchecked 警告）：
@SuppressWarnings("unchecked")
List<Integer> intList = (ArrayList) list;

// println(Object) 只需 Object 引用，javac 不插入 checkcast Integer，竟能打印出 "Hello"！
System.out.println(intList.get(0)); // 输出: Hello

// 一旦需要拆箱或赋给 Integer 变量，字节码执行 checkcast Integer，直接 say goodbye：
int value = intList.get(0); // ClassCastException: String cannot be cast to Integer
```

类型擦除带来的典型推论：

1. 运行时 `new ArrayList<String>().getClass() == new ArrayList<Integer>().getClass()` 结果为 `true`（运行时都是 `ArrayList.class`）。
2. 不能用基本类型作为类型实参（只能 `List<Integer>`，不能 `List<int>`）。
3. 不能 `new T()`、不能 `new T[10]`、不能写 `obj instanceof List<String>`（只能写 `obj instanceof List<?>`）。

- `List<String> list = new ArrayList<>(); list.add(100);` 编译错误；
- `LinkedList list = new LinkedList(); list.add(true); list.add("red"); list.add(100);` 不带泛型实参时退化为原始类型，自动装箱为 `Object` 均可加入，`list.size()` 输出 `3`。

### 泛型类与泛型方法

**只有方法自身声明了类型参数列表 `<...>` 的方法，才是泛型方法**；仅仅使用了类上声明的 `T` 的普通方法不是泛型方法。

```java
public class Box<T> {
    private T value;

    // 普通成员方法：使用的是类声明的类型参数 T
    public void setValue(T value) {
        this.value = value;
    }

    // 泛型方法：在返回值前声明了独立的类型参数 <E>，与类的 T 无关
    public <E> void printItem(E item) {
        System.out.println(item);
    }

    // 静态方法无法使用类的类型参数 T，必须声明为自己的泛型方法
    public static <E> E firstOf(List<E> list) {
        return list.isEmpty() ? null : list.get(0);
    }
}
```

> [!Warning] 不要在实例泛型方法上复用类名里的 T
> 如果在 `Box<T>` 中写 `public <T> void bad(T value) { this.value = (T) value; }`，方法上的 `<T>` 会**遮蔽**（Shadow）类上的 `T`，此时 `(T) value` 转成的是**方法的 `T`** 而不是**类的 `T`**，直接导致**编译错误**（`incompatible types`）。
>
> 泛型方法请始终使用不同的类型参数字母（如 `<E>`、`<R>`）。

### 通配符（必考）

外文名 Wildcard，如果你打 Apex，这就是外卡的英文。

| 写法 | 名称 | 含义与约束 | 适用方向（PECS 原则） |
| :-: | :-: | :-- | :-- |
| `<?>` | 无界通配符 | 匹配任意泛型类型 | 只读为 `Object`（不可写入除 `null` 外元素） |
| `<? extends T>` | **上界通配符** | 传入类型必须是 `T` 或 **`T` 的子类** | **Producer Extends**（只安全读出为 `T`，不可写入） |
| `<? super T>` | **下界通配符** | 传入类型必须是 `T` 或 **`T` 的父类** | **Consumer Super**（可安全写入 `T` 及子类，读出为 `Object`） |

> [!Tip] 考场速记
> 看到 `<? _ T>` 填空：题目说“某类型 `T` 的**父类**”就填 **`super`**；题目说“某类型 `T` 的**子类**”就填 **`extends`**。

### 拓展对比：Java vs Kotlin vs .NET (C#) 泛型

| 对比维度 | Java | Kotlin (JVM) | .NET (C#) |
| :-: | :-- | :-- | :-- |
| 实现机制 | **类型擦除**（编译期检查，运行时擦除） | JVM 平台上**同样存在类型擦除** | **具化泛型（Reified Generics）**，IL 与 CLR 在运行时完整保留类型信息 |
| 型变写法 | **使用处型变**（每次用时写 `? extends` / `? super`） | **声明处型变**（类 / 接口定义时写 `out T` 协变、`in T` 逆变，省去大量通配符） | 接口 / 委托支持声明处型变（`out T` / `in T`） |
| 绕过擦除 / 运行时类型 | 无法直接获取 `T`，通常需额外传入 `Class<T>` | 仅 `inline` 函数可通过 **`reified T`** 在调用点内联展开，从而使用 `T::class` / `is T` | 原生支持 `typeof(T)`、`obj is List<string>`、`new T()`（配合 `where T : new()`） |
| 值类型支持与开销 | 不支持基本类型，必须装箱（`Integer`），有堆内存与拆装箱开销 | JVM 装箱与 Java 相同（除特化数组如 `IntArray`） | **原生支持值类型**（`List<int>` 无装箱、连续内存，性能极佳）；JIT 为不同**值类型**生成特化机器码（有少量代码膨胀），所有**引用类型**共享同一份 JIT 机器码 |

> [!Note] 澄清常见误区
> Kotlin 的 `out`（协变）和 `in`（逆变）解决的是 Java **通配符使用繁琐**（使用处型变）的问题，而**不是**解决类型擦除；Kotlin 缓解类型擦除的机制是 `inline` + `reified`（且仅限于内联函数，泛型类在 JVM 上仍会被擦除）。可恶的 JVM！

---

## 反射（Reflection）

反射允许程序在**运行时**动态获取类的结构信息（构造方法、字段、方法、注解等），并动态创建实例、调用方法或读写字段——甚至绕过 `private` 访问修饰符。

### 核心 API

1. 获取 `Class<?>` 对象的三种方式：
   - `Singleton.class`：通过类名直接获取（最常用，不触发静态初始化）；
   - `obj.getClass()`：通过已有对象实例获取；
   - `Class.forName("<ClassName>")`：通过全限定类名字符串动态加载。
2. `getXxx` vs `getDeclaredXxx` 的区别：
   - `getConstructor` / `getField` / `getMethod`：只能获取 **`public`** 成员（包含从父类继承的 `public` 成员）；
   - `getDeclaredConstructor` / `getDeclaredField` / `getDeclaredMethod`：**获取本类声明的所有成员（包括 `private`）**，不含父类成员。
3. 暴力突破访问权限：调用 `setAccessible(true)` 关闭 Java 语言访问检查，即可访问私有构造方法或私有字段。

### 反射破坏单例

```java
import java.lang.reflect.Constructor;

public class SingletonTest {
    public static void main(String[] args) throws Exception {
        // 1. 获取 Singleton 的 Class 对象
        Class<?> objectClass = Singleton.class;

        // 2. 获取无参私有构造方法（注意必须用 getDeclaredConstructor！）
        Constructor<?> constructor = objectClass.getDeclaredConstructor();

        // 3. 取消私有访问权限检查
        constructor.setAccessible(true);

        // 4. 通过构造器创建新的实例（注意 Constructor<?> 返回 Object，需强转为 Singleton）
        Singleton newInstance = (Singleton) constructor.newInstance();
    }
}
```

> [!Warning] 考场细节 & 防御方式
>
> 1. 千万别把 `getDeclaredConstructor()` 误写成 `getConstructor()`（后者拿不到 `private` 构造方法，会抛 `NoSuchMethodException`）！
> 2. 因为题干声明的是 `Constructor<?>`，`constructor.newInstance()` 编译期返回 `Object`，赋值给 `Singleton` 时务必加上 **`(Singleton)` 强制类型转换**（或者声明为 `Constructor<Singleton>`）。
> 3. 如何抵御反射破坏？
>    - 饿汉式在私有构造方法内加判断：`if (instance != null) throw new RuntimeException("禁止反射破坏单例");`；
>    - 更彻底的方式是使用**枚举单例**（`enum Singleton { INSTANCE; }`），`Constructor.newInstance` 源码中显式拦截枚举类并直接抛出 `IllegalArgumentException`。

### 反射读写私有字段示例

```java
Field field = User.class.getDeclaredField("name");
field.setAccessible(true);
field.set(userObj, "NewName"); // 若是静态字段，第一个参数传 null
```

### 终极问答：`final`、`static`、`const` 能通过反射修改吗？

结论不能一刀切，必须区分修饰符与语言：

| 修饰符 | 反射能否修改 | 底层原因与注意事项 |
| :-: | :-: | :-- |
| **Java `static`（非 `final`）** | ✅ **完全可以** | `field.setAccessible(true); field.set(null, newVal);`（对象参数传 `null` 即可）。 |
| **Java 实例 `final`（非编译期常量）** | ✅ **可以修改** | 例如在构造方法中赋值的 `private final int x;`：反射调用 `field.set(obj, 88)` 会直接修改堆内存中的字段值，后续正常读取 `obj.x` 也会看到 `88`。 |
| **Java 实例 `final`（编译期常量）** | ⚠️ **改了也看不到** | 如 `private final int x = 10;`（基本类型或字符串字面量直接初始化）：反射虽然能改内存槽位（`field.get(obj)` 返回新值），但 `javac` 已经在所有直接读取 `obj.x` 的字节码处**把 `10` 内联写死**了，直接读 `obj.x` 依然是 `10`！ |
| **Java `static final`** | ❌ **现代 JDK 无法修改** | JDK 12+ 屏蔽了 `Field.modifiers` 字段的反射访问，调用 `field.set(null, ...)` 直接抛出 `IllegalAccessException`（即便在远古 JDK 8 时代用黑魔法去掉 `FINAL` 标记，也对编译期内联常量无效）。 |
| **`const`** | ❌ **不可修改** | **Java 中 `const` 只是保留字**，无法用来声明变量（Java 用 `static final`）；**C# 中 `const` 是纯粹的编译期常量**，直接内联进 IL 指令，运行时根本没有可写内存槽位（反射赋值抛 `FieldAccessException`），C# 中对应 Java 运行时 `final` 且可被反射修改的是 `readonly`。 |
