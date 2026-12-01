---
title:     堆栈
published: 2024-10-28
updated:   2024-10-28
tags:     [数据结构]
category:  Post
pinned:    false
---

## 堆栈🤣

人们常说“堆栈”，但堆和栈却是两种完全不同的数据结构。

堆(Heap)是完全二叉树，栈是一个LIFO(先进后出, 后进先出)结构。

更逆天的是，这里的堆栈跟内存的堆栈又不是一个东西。

### 内存的堆

这不是程序员的内存访问禁区。用人话讲，堆区是一块专门用于动态分配的内存区域。

尽管你可以在堆申请任意大的内存，但是超过物理内存仍然会引发 Stack Overflow（谁知道呢？）。

#### 你在干什么，堆全都知道

现在腾出来一块空间用来接收你申请的数组。

```c
#include <stdlib.h>

int main()
{
  int *p = calloc(2, sizeof(int));
}
```

当你访问 `p[2]` 时，有可能（或大概率）不会引发错误。这是因为：在堆上分配内存时，系统在堆区找一块适合大小的空间供程序使用。它的下边还有空间呢。

#### 学 C 的，不 free 都不是人

你有没有遇到过内存泄漏？小子，当你申请了一个超级大的内存，在程序结束前忘记释放了，你的内存可用空间会变少得可怜。

被申请的内存在没有被标记为已被回收的情况下，是不能被其他程序申请的。“泄漏”一词不甚准确，它确实泄漏了，但也不能正常访问。

#### 开了一天电脑，可用内存越来越少

是的！正是因为堆的分配是不固定的，所以会产生内存碎片。这样就要通过一些高级语言的内存回收机制（或你使用psapi32.dll或kernel32.dll手搓GC）进行“垃圾清理”。

堆的生命周期取决于程序，直到被释放前，它仍存在于内存的某个阴暗的角落。

### 内存的栈

#### 这是一个正经的内存的 private 区域

在程序执行中，内存就被分成几个区域，其一就是栈。

这里的栈主要用于保存函数和临时或局部变量，称为“栈帧”(Stack Frame)。

当你调用一个函数（面向对象：方法、字段、属性、成员甚至类）时， **系统** 会自动给你为这个东西分配一个栈帧，包含这个东西的所有局部(临时)数据。

当这个东西被 `return` 了，栈帧就被销毁了。

#### 这样就很好理解为什么栈是 LIFO 结构了

考虑如下代码：

```c
#include <stdio.h>

int foo()
{
  return 0;
}

int bar()
{
  return foo();
}

int main()
{
  printf("%d", bar());
  return 0;
}
```

然后我们用一个图来表示一下各函数的栈帧相对位置。

![栈帧示例]({{ '/assets/posts/2024-10-28-heap-and-stack/stack_frame.png' | relative_url }})

#### Stack Overflow

栈的大小 **通常** 是固定的，它由操作系统负责管理，随着函数调用动态增减。

当满栈了（例如，递归过深），就会引发栈溢出，也就是 Stack Overflow。

当然，都由操作系统管理了，内存的栈不需要我们手动管理。它的生命周期，哎，很短。

### 数据结构的堆

别被骗了，这玩意是个完全二叉树。你听过堆排序吧？

堆树的节点需要满足大堆或小堆需求。

#### 大堆

- 根节点最大，子节点都小。
- 子节点相对最大，它的子节点都小。
- 同深度节点不可比。

小堆同理。这个堆实际上是为了优化排序准备的，上升到接口层面用处不大。具体生成堆请移步[二叉树]({{ '/2024/10/29/binarytree/' | relative_url }})。

### 数据结构的栈

作为一种 ADT ，栈结构可以被定义为结构体或类。

它常用于一些算法中，比如：DFS、表达式求值、Callback and Trace、反向字符串等等。

下面来简单实现一下栈。**为了适应屏幕宽度，特别调整了代码书写。**

```c
#include <stdlib.h>
#include <stdio.h>

#define MaxSize 40

typedef int DataType;

typedef struct stack {
    DataType data[MaxSize];
    int top; // 栈顶指针
} Stack;

void InitStack(Stack *s) {
    if (s == NULL) return;
    s -> top = -1;
}

int Push(Stack *s, const DataType e) { // 压栈
    if (s == NULL) return 0;
    if (s -> top == MaxSize - 1) return 0;
    s -> top++;
    s -> data[s -> top] = e;
    return 1;
}


int Pop(Stack *S, DataType *e) { // 出栈
    if (S == NULL) return 0;
    if (S -> top == -1) return 0;
    *e = S -> data[S -> top];
    S -> top--;
    return 1;
}

int GetTop(const Stack S, DataType *e) { // 获取栈顶元素
    if (S.top == -1) return 0;
    *e = S.data[S.top];
    return 1;
}
```
