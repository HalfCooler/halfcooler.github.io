---
title:     二叉树
published: 2024-10-29
updated:   2024-10-29
tags:     [数据结构]
category:  Post
pinned:    false
---

## 二叉树是啥

一个节点最多有两个子节点，这是“二叉”的由来。

如果这个二叉树的排序是

```plain
    1       depth = 0
  2   3     depth = 1
 4 5 6 7    depth = 2
8 9 ...     depth = 3
```

一行总是左侧满节点，右侧为空，那么它是一个完全二叉树(Complete Binary Tree)。

要是所有节点都被填满的话，这个叫做满二叉树(Full BiTree)。

当然我们希望一组数据可以填满整个二叉树，这组数据必须是 $2^n - 1$ 个，其中 $n \in Z_+$ 。

很多情况下数据个数并不满足，那么我们退而求其次使用 `CBT` 。

### 完全二叉树

这是极好的，它拥有很多奇奇怪怪的性质，比如：节点索引总满足

```plain
   i
2i  2i + 1
```

不信你试试。完全二叉树还有更多优秀的性质，不过用处不大。

下面来讲一下完全二叉树的四种遍历方式。

### 遍历（轮询）

#### 一、顺序遍历

以完全二叉树索引的方式填充数据。仍以上方的树为例，第 `i` 个进来的数据就被放在索引为 `i` 的位置上。

这很简单，而且是多数 `Online Judge Platform` 喜欢使用的数据 **输入** 方式。

这种遍历方式看起来人畜无害，但真正实现很烦人，个人评价是不如后三。

下面给出一种实现方案。

```c
#include <stdio.h>
#include <stdlib.h>

typedef struct BinaryTreeNode {
    int index;
    struct BinaryTreeNode *left, *right;
} BiTree;

BiTree* createNode(const int index) {
    BiTree* newNode = malloc(sizeof(BiTree));

    newNode -> index = index;
    newNode -> left = newNode -> right = NULL;
    return newNode;
}

BiTree* createTree(int* nodes, const int index, const int size) {
    if (nodes == NULL) return NULL;
    if (index >= size || nodes[index] == -1) return NULL;
    
    BiTree* root = createNode(nodes[index]);

    root -> left = createTree(nodes, 2 * index + 1, size);
    root -> right = createTree(nodes, 2 * index + 2, size);
    return root;
}
```

其中 `createTree(int*, const int, const int)` 给出了使用一个顺序表初始化一个完全二叉树的方案。

我们使用 `createTree(int* array, 0, sizeof(array) / sizeof(int))` 就可以返回使用 `array` 和顺序遍历创建的完全二叉树了。

#### 二、前(pre)/中(in)/后(post)序(Order)遍历(Traverse)

```c
void preOrderTraverse(const BiTree* node) {
    if (node == NULL) return;
    // Here let your wanted come true
    preOrderTraverse(node -> left);
    preOrderTraverse(node -> right);
}

void inOrderTraverse(const BiTree* node) {
    if (node == NULL) return;
    inOrderTraverse(node -> left);
    // Here let your wanted come true
    inOrderTraverse(node -> right);
}

void postOrderTraverse(const BiTree* node) {
    if (node == NULL) return;
    postOrderTraverse(node -> left);
    postOrderTraverse(node -> right);
    // Here let your wanted come true
}
```

不懂的下边评论，这个我实在不想写了。

