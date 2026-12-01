---
title:     LINQ
published: 2024-12-01
updated:   2024-12-07
tags:     [.NET]
category:  Post
pinned:    false
---

参考[Microsoft Docs](https://learn.microsoft.com/zh-cn/dotnet/csharp/linq/)

## 这是Linq

**LINQ**，全称为 `Language Integrated Query`，中文叫作“语言集成查询”。这是一项微软为了优化SQL而诞生的设计。

现在 `C#` 也原生支持 `Linq` 功能，但普遍使用的 `.NET 4.7.2` 和 `4.8` 仍然无法展示它的威力。下面给几个例子。

## 新版本特性

嗨，这里是 `C# 9.0`，我将带你看到这些新内容：

- 新版类型构造器

`C#` 编译器成功将 `var` 关键字从变量声明移植到了对象构造上：

```csharp
public class Test
{
  // 有这个没这个都一样 if 没有参数
  public Test() { }
}

public class Program
{
  public static Test oldA = new Test();
  public static Test A = new();
}
```

- 集合表达式、System.Index、System.Range

这东西简直不要太好，我们 `C#` 也能像 `Python` 一样直接索引列表了。

```csharp
using System.Collections.Generic;

public class Program
{
  public static List<string> oldB = new List<string>();
  public static List<string> B = [];

  // If you want say the original size of B, you can:
  public const int size = 8;
  public static List<string> newB = new(size);

  // 假设我们已经对 B 进行一些操作
  private void OnInitialize()
  {
    var part = newB[^1];
  }
}
```
