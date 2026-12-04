---
title:     二叉树
published: 2024-10-29
updated:   2024-10-29
tags:     [数据结构, 笔记]
category:  Post
pinned:    false
---

## 二叉树是啥

一个节点最多有两个子节点（左子节点和右子节点），这是“二叉”的由来。

如果一棵二叉树按层从上到下、从左到右排列如下：

```plain
    1       level = 1 (depth = 0)
  2   3     level = 2 (depth = 1)
 4 5 6 7    level = 3 (depth = 2)
8 9 ...     level = 4 (depth = 3)
```

除最后一层外，每一层都被完全填满，且最后一层的节点都连续集中在最左侧，那么它是一棵**完全二叉树**。

如果每一层的节点都被完全填满，那么它是一棵**满树**（完美二叉树）。

> **Full Binary Tree** 指的是“每个节点要么有 0 个子节点，要么有 2 个子节点”（不要求所有叶子节点都在同一层），并不是咱们常说的满树。

对于一棵层数（高度）为 $h$（$h \in \mathbb{Z}_+$，根节点为第 1 层）的完美二叉树，它的节点总数一定是 $2^h - 1$ 个（若按根节点 `depth = 0` 计，最大深度为 $d$，则节点总数为 $2^{d+1} - 1$）。

很多情况下数据个数并不刚好满足 $2^h - 1$，这时我们退而求其次使用完全二叉树。

### 完全二叉树 Complete Binary Tree

完全二叉树拥有非常实用的性质，最核心的一点就是它非常适合用**数组（顺序存储）**来表示。

当根节点编号从 **1** 开始（1-based）时，索引为 `i` 的节点满足：

```plain
    i
2i    2i + 1
```

即左子节点为 `2i`，右子节点为 `2i + 1`，父节点为 `i / 2`（向下取整）。

而在 C/C++ 等语言中数组下标通常从 **0** 开始（0-based），此时索引为 `i` 的节点满足：

```plain
      i
2i + 1  2i + 2
```

即左子节点为 `2i + 1`，右子节点为 `2i + 2`，父节点为 `(i - 1) / 2`（`i > 0`）。

不信你试试。正是因为这个性质，像**二叉堆（优先队列）**这样的经典数据结构可以直接基于数组实现，无需额外存储左右指针。

### 从数组构建二叉树

如果有一组按完全二叉树层序排列的数组（约定 `-1` 表示空节点），可以利用上面 0-based 的下标映射关系把它还原成链式存储的二叉树：

```c
#include <stdio.h>
#include <stdlib.h>

typedef struct BinaryTreeNode {
    int val;
    struct BinaryTreeNode *left, *right;
} BiTree;

BiTree* createNode(const int val) {
    BiTree* newNode = malloc(sizeof(BiTree));
    if (newNode == NULL) return NULL;

    newNode->val = val;
    newNode->left = newNode->right = NULL;
    return newNode;
}

BiTree* createTree(const int* nodes, const int index, const int size) {
    if (nodes == NULL) return NULL;
    if (index < 0 || index >= size || nodes[index] == -1) return NULL;

    BiTree* root = createNode(nodes[index]);
    if (root == NULL) return NULL;

    root->left = createTree(nodes, 2 * index + 1, size);
    root->right = createTree(nodes, 2 * index + 2, size);
    return root;
}
```

调用示例：

```c
int array[] = {1, 2, 3, 4, 5, 6, 7, 8, 9};
int size = sizeof(array) / sizeof(array[0]);
BiTree* root = createTree(array, 0, size);
```

> [!Caution] 必坑指南
> `sizeof(array) / sizeof(array[0])` 只能用于真正的数组变量，不能用于退化后的指针 `int*`（对指针使用 `sizeof` 得到的是指针本身的字节数，而不是数组长度）。
>
> 这种按 `2i + 1`、`2i + 2` 映射的方式适合完全二叉树或较稠密的树；对于极度倾斜的二叉树，数组会浪费大量空间（许多 OJ 平台如 LeetCode 采用的是省略空节点子位置的紧凑层序序列化）。

### 二叉树的四种遍历方式

下面来讲一下**二叉树**（不限于完全二叉树）最常见的四种遍历方式。遍历是指按某种规则不重不漏地访问树中的每一个节点（不会有人还不知道怎么访问节点吧）。

#### 一、层序遍历（Level-order Traversal）

层序遍历属于广度优先搜索（BFS），即按层从上到下、每层从左到右依次访问节点。

这种遍历方式看起来人畜无害，但在 C 语言里没有现成的队列容器，需要自己维护一个队列（或者用数组模拟队列），写起来比后面三种递归遍历麻烦很多。

下面给出一种用定长数组模拟队列的简单实现：

```c
void levelOrderTraverse(const BiTree* root) {
    if (root == NULL) return;

    const BiTree* queue[1024]; // 简单示例，实际工程中咱使用动态队列或按节点数分配
    int front = 0, rear = 0;

    queue[rear++] = root;
    while (front < rear) {
        const BiTree* node = queue[front++];
        printf("%d ", node->val);

        if (node->left != NULL) queue[rear++] = node->left;
        if (node->right != NULL) queue[rear++] = node->right;
    }
}
```

#### 二、前（Pre）/ 中（In）/ 后（Post）序（Order）遍历（Traversal）

这三种遍历都属于深度优先搜索（DFS），区别仅在于**访问当前根节点**的时机不同：

- **前序遍历**：根 → 左 → 右
- **中序遍历**：左 → 根 → 右
- **后序遍历**：左 → 右 → 根

```c
void preOrderTraverse(const BiTree* node) {
    if (node == NULL) return;
    printf("%d ", node->val); // 访问节点
    preOrderTraverse(node->left);
    preOrderTraverse(node->right);
}

void inOrderTraverse(const BiTree* node) {
    if (node == NULL) return;
    inOrderTraverse(node->left);
    printf("%d ", node->val); // 访问节点
    inOrderTraverse(node->right);
}

void postOrderTraverse(const BiTree* node) {
    if (node == NULL) return;
    postOrderTraverse(node->left);
    postOrderTraverse(node->right);
    printf("%d ", node->val); // 访问节点
}
```
