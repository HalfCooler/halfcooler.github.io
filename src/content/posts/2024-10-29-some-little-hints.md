---
title:     一些小技巧
published: 2024-10-29
updated:   2026-12-03
tags:     [日记]
category:  Post
pinned:    false
---

## Git 总是连不上？

1. 删 `HTTP` 代理 `git config --global --unset http.proxy`
2. 删 `HTTPS` 代理 `git config --global --unset https.proxy`
3. 加 `git` 在 `socks5` 上的代理 `git config --global http.proxy socks5://127.0.0.1:<Port>` 以及 `git config --global https.proxy socks5://127.0.0.1:<Port>`

- 别忘了把代理调成你自己的端口！

## 如何让你的提交打上 Verified 标签？

1. 不用 GPG（还得下 gpg4win），用 SSH Signing Key。
2. `cat ~/.ssh/id_ed25519.pub` 或其他公钥。如果你没有，就 `ssh-keygen` 按照提示生成一个（通常情况下一路回车就行了）。
3. 注意这个公钥以 `ssh-ed25519` 开头，以你自己的账户名@设备名称即 `user@host` 结尾，中间是公钥内容。`~/` 指用户账户文件夹（Windows）或用户根目录（Linux / Mac）。
4. 把公钥复制到 GitHub 的账户头像点击，`Settings` -> `SSH and GPG keys` -> `New SSH key`。
5. 随便起个名字，粘贴公钥，**注意必须选择 Signing Key**，不是 Authentication Key。然后保存。
6. 在本地 Git 全局配置：

    ```bash
    git config --global user.name "<你的用户名>"
    git config --global user.email "<你的邮箱>" # 确保和 GitHub 账户邮箱一致
    git config --global gpg.format ssh
    git config --global user.signingkey <公钥路径或者直接粘贴>
    git config --global commit.gpgsign true
    ```

7. 在 Visual Studio Code 中确保 `git.enableCommitSigning` 为 true。
8. Visual Studio 和 JetBrains IDE 不用配置，它们自动读取系统的 Git 配置。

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

PS：当年 MS-DOS 的命令解释器可有意思了，它会把 `.` 当成截断，也就是你打 `cd..` 它会把 `cd` 当成命令，`..` 当成参数。同样地，`cd/d` 也会被当成 `cd` 命令，`/d` 当成参数。

PowerShell 的解释器比当年的严格很多，但唯独这几个特例被保留了下来。

```powershell
cd..
cd\
cd~
```
