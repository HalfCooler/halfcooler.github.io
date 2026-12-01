---
title:     一些小技巧
published: 2024-10-29
updated:   2024-12-11
tags:     [日记]
category:  Post
pinned:    false
---

## Git 总是连不上?

1. 删 `HTTP` 代理 `git config --global --unset http.proxy`
2. 删 `HTTPS` 代理 `git config --global --unset https.proxy`
3. 加 `git` 在 `socks5` 上的代理 `git config --global http.proxy socks5://127.0.0.1:<Port>` 以及 HTTPS

- 别忘了把代理调成静态端口！

## 如何批量删除父级文件夹保留子文件?

把他扔到要处理的文件夹父级就好了。

```bat
for /d %%a in (*) do (
    xcopy "%%a\*.*" . /e
    rd "%%a" /s /q
)
```

## 批处理如何更改当前运行的文件夹？

光 `cd` 是不行的，得 `cd /d`。

PS：当年 MS-DOS 的命令解释器可有意思了，它会把 `.` 当成截断符号，也就是你打 `cd..` 它会把 `cd` 当成命令，`..` 当成参数。同样地，`cd/d` 也会被当成 `cd` 命令，`/d` 当成参数。

PowerShell 的解释器比当年的严格很多，但唯独这几个特例被保留了下来。

```powershell
cd..
cd\
cd~
```
