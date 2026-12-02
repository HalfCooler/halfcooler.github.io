---
title:     C# 垃圾回收
published: 2024-10-30
updated:   2026-12-02
tags:     [.NET]
category:  Post
pinned:    false
---

## 回收站

一些该死的程序（运行中）总是因为设计它的程序员的一些粗心大意而忘记了回收它们使用过的内存，从而导致随着计算机运行，可用内存越来越少的怪现象。

而每次想要清理内存垃圾的时候，在网络上总会搜索到什么所谓的“360 安全卫士”、“金山毒霸”、“腾讯电脑管家”甚至“微软电脑管家”等软件，然后它们会有“加速球”。

那问题来了：作为一只程序员，为什么不自己手写一段清理垃圾的程序呢？

> 问得好，不过在动手之前，我们得先分清两件经常被混为一谈的事：**操作系统层面的内存管理**（如工作集裁剪），和**编程语言运行时层面的垃圾回收**（GC）。
>
> 操作系统当然不会为你提供“针对编译语言的垃圾回收 API”，对象的垃圾回收是由语言运行时在进程内部自己完成的。
>
> 而那些“一键加速”软件之所以能在 Windows 上让任务管理器里的内存占用瞬间掉下来，靠的其实是 Windows 提供的一系列进程状态与工作集管理 API。

我们以 `psapi.h` 为例。[Microsoft Docs](https://learn.microsoft.com/zh-cn/windows/win32/api/_psapi/) 对该扩展库给了如下定义：这是一个“进程状态 API”。它包含了以下函数：

```cpp
EmptyWorkingSet
EnumDeviceDrivers
EnumPageFilesA
...
GetDeviceDriverFileNameA
GetMappedFileNameA
...
GetWsChanges
GetWsChangesEx
...
QueryWorkingSet
QueryWorkingSetEx
...
```

进程在运行过程中产生的内存问题，常涉及两个方面：**内存碎片**与**不再使用的“死亡”对象**。以 C#（.NET CLR）为例，垃圾回收器在托管堆上主要通过下面两种手段来处理它们。

> CLR 就是公共语言运行时，负责统筹管理 .NET 平台上所有语言的运行时环境。它提供了内存管理、线程管理、异常处理、垃圾回收等功能。

### 第一，整理内存碎片（压缩 / Compaction）

托管堆上的对象是一块一块动态分配的，经过反复创建和销毁之后，存活对象之间很容易留下零散的空闲缝隙（内存碎片）。

例如 Best-Fit 分配策略，在 [HitszCsReexam](https://halfcooler.github.io/HitszCsReexam/questions/) 题库搜索 `zuijiashipei` 就能看到一个例子。

最直观的解决办法就是：**把存活的对象往一侧紧凑移动（压缩）**。示意图如下：

```text
压缩前（托管堆）：
[ Object A (32B) ][ Idle (16B) ][ Object B (64B) ][ Idle (24B) ][ Object C (16B) ]

压缩后（托管堆）：
[ Object A (32B) ][ Object B (64B) ][ Object C (16B) ][        Idle (40B)        ]
```

每个对象的大小都不一样，移动之后原本指向它们的引用怎么办？

整理内存碎片，通常会联想到分页机制。但操作系统的**内存分页**，救不了 .NET 的托管堆碎片。

托管堆里的对象通常很小，远小于一页（通常是 4KB）。即使底层物理内存已经通过分页映射成连续的虚拟地址，虚拟地址内部依然会被小对象切得支离破碎（留下 16B、24B 的小空隙）。所以 GC 没法靠“改页表”来把 Object B 无缝贴到 Object A 后面。

GC 将分页内部的这些碎片实打实地重新编排到了一起，并同时自动更新了它们的引用指针。

**托管的力量！**

不过，对于大于等于 `85,000` 字节的大对象，.NET 会把它们放进大对象堆（LOH），因为搬运成本太高，默认不会主动压缩。（当然你硬要运也行）

请注意，这种方式并不能凭空扩大可用内存总量，它只是把零散的空闲块拼合在了一起。相当于你一块 1TB 的硬盘，分成两个卷就会导致：一个卷剩点，另一个卷也剩点，加起来够下载，分开就很尴尬的状态。

> [!Warning] 允许的不安全代码
> 尽管你在 C# 中使用了 `unsafe` 并像 C / C++ 那样直接操作指针，并担心“指针移动”会不会破坏对象引用，实际上 GC 不会干预你对非托管内存的操作——因为这些内存（大多）位于栈上。
>
> 如果你心血来潮将托管堆上的某个对象的引用（例如 `int[]` 的某个元素的指针）传给了非托管代码，而没有告诉 GC 别去动它：一旦被 GC 压缩，你的指针就悬空了，接下来对这个指针的访问就变成了**未定义行为**。轻则读出垃圾数据（修改导致内存损坏），重则直接 `AccessViolationException`。
>
> 好消息——C# 编译器和 CLR 为你提供了两道关卡：[`fixed` 语句](https://learn.microsoft.com/zh-cn/dotnet/csharp/language-reference/statements/fixed) 和 [`GCHandle`](https://learn.microsoft.com/zh-cn/dotnet/api/system.runtime.interopservices.gchandle?view=net-11.0)，可以让你在非托管代码访问托管对象时“锁住”它们，避免 GC 压缩时移动。

### 第二，清理“死亡”内存（标记清除 & 工作集裁剪）

现代操作系统在进程彻底退出后，内核会自动回收该进程占用的全部用户态内存，一般不会存在程序关了还占着地盘不放的情况（会有人这样想的）。

真正需要清理的“死亡”内存，是指**正在运行的进程内部**已经不再被任何地方引用、却还占着堆空间的对象。

> 最简单直接的方式就是杀了进程，但显然不符合“加速球”的初衷。

在 C# 中，CLR 的垃圾回收器采用**分代回收**（Gen 0 / Gen 1 / Gen 2）以及**标记清除**（Mark-and-Sweep）机制：它会从根引用（GC Roots，如当前调用栈的局部变量、静态变量等）出发，顺藤摸瓜标记所有仍然“存活”的对象，然后把没被标记到的“死亡”对象回收掉。

而如果我们想用 C# 模拟开头提到的“内存清理工具”，通常会把 **.NET 的 `GC.Collect()`** 和 **`psapi.dll` 的 `EmptyWorkingSet`** 结合起来，通过 P/Invoke 平台调用 Windows API 来裁剪进程的工作集：

```csharp
using System;
using System.Diagnostics;
using System.Runtime.InteropServices;

internal static class MemoryCleaner
{
    [DllImport("psapi.dll", SetLastError = true)]
    private static extern bool EmptyWorkingSet(IntPtr hProcess);

    /// <summary>
    /// 清理当前进程的托管垃圾，并请求操作系统裁剪工作集
    /// </summary>
    public static void CleanCurrentProcess()
    {
        // 1. 强制触发 .NET 垃圾回收（实际开发中通常不建议频繁手动调用）
        GC.Collect();
        GC.WaitForPendingFinalizers();
        GC.Collect();

        // 2. 调用 Windows API，将进程当前的工作集页面尽量移出物理内存
        using Process current = Process.GetCurrentProcess();
        EmptyWorkingSet(current.Handle);
    }

    /// <summary>
    /// 模拟“一键加速”：尝试裁剪所有可访问进程的工作集
    /// </summary>
    public static void TrimAllProcesses()
    {
        foreach (Process process in Process.GetProcesses())
        {
            try
            {
                EmptyWorkingSet(process.Handle);
            }
            catch
            {
                // 系统进程或权限不足的进程会抛出异常，跳过即可
            }
            finally
            {
                process.Dispose();
            }
        }
    }
}
```

### 与 Java 的异曲同工之处

Java HotSpot VM 也有类似的垃圾回收机制。如果你同时也写 Java，看到这里一定会觉得非常眼熟。

.NET CLR 的 GC 和 JVM 的 GC 在底层设计哲学上其实一脉相承：

1. **都基于“可达性分析”，而不是引用计数**

   两者都不会只靠记录“有几个引用指向我”来判断生死（否则遇到 `A -> B -> A` 这种循环引用就 GG 了），而是都会从 **GC Roots** 出发。只要从根出发连不上，哪怕内部互相引用成环，也一样会被当作垃圾回收。
2. **都信奉“分代假说”（Generational GC）**

   现实程序中绝大多数对象都是“朝生暮死”的临时变量。因此两边都不约而同地把堆按对象年龄分层：
   - **C#（.NET）**：分为 `Gen 0`、`Gen 1`、`Gen 2`（另设大对象堆 LOH 等特殊区域）；
   - **Java（JVM）**：经典分代模型分为新生代（Young，含 Eden 与 Survivor 区）和老年代（Old），连较新的分代 ZGC 也回归了分代思路。

   这样就能高频、低成本地清理“短命对象”，只有熬过多次回收的“老登”才会晋升到老年代，大幅减少全堆扫描的开销。
3. **核心算法与优化方向高度一致**

   无论是标记-清除（Mark-Sweep）、整理压缩（Compact / Copy），还是为了压低 **STW（Stop-The-World，暂停所有用户线程）** 停顿而引入的并发 / 后台回收机制（.NET 的 Background GC、JVM 的 G1 / ZGC / Shenandoah），本质上都在解决同一套矛盾：**吞吐量、内存碎片与低延迟之间的平衡**。
4. **对待“手动 GC”的态度如出一辙**

   C# 有 `GC.Collect()`，Java 有 `System.gc()`，但两边的官方最佳实践都是：**没事别乱写**。Java 的 `System.gc()` 甚至只是给 JVM 提个建议（还可能被 `-XX:+DisableExplicitGC` 直接无视）；C# 的 `GC.Collect()` 虽然会真去回收，但会打乱运行时自己摸索出的分代回收节奏，往往得不偿失。

> 当然，两者也有各自的小特色：比如 C# 原生支持 `struct` 值类型，很多轻量数据可以直接放在栈上或内联存储，天生能帮 GC 减负；而 JVM 生态则提供了更多可自由切换的独立 GC 实现（G1、ZGC、Shenandoah 等），.NET 则主要是在同一套分代 GC 框架下通过 Workstation / Server GC 等模式来适配客户端与服务端场景。

### 尾声：真的需要手动“一键清理”吗？

运行上面的 `EmptyWorkingSet` 后，你会发现任务管理器里的内存占用确实“嗖”地一下降了下来——这正是很多电脑管家“加速球”让人觉得立竿见影的秘密。

但它其实**并没有真正消灭内存泄漏**，只是强行把进程暂时没用到的物理内存页移出工作集（放到系统的备用列表或换出到页面文件）。一旦程序再次访问这些数据，CPU 就会触发缺页中断（Page Fault）再把它们重新拉回物理内存，反而可能造成短暂卡顿。

因此，在日常 C# / .NET 开发中：

- **托管内存**：放心交给 CLR 的自动 GC 就好，不必手动频繁调用 `GC.Collect()`；
- **非托管资源**（文件句柄、数据库连接、网络连接等）：老实儿地实现，或使用 `IDisposable` 与 `using` 语句及时释放（别瞎引用托管资源），才是避免内存泄漏的正道。
