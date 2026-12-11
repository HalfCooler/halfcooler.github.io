---
title:     Windows 异常处理
published: 2026-12-07
updated:   2026-12-07
tags:     [Windows, 操作系统, 笔记]
category:  Post
pinned:    false
---

不像 Linux 内核向进程投递异步信号来处理事件，现代 Windows（指 Windows NT）内核使用了一套以 `NTSTATUS` 为核心状态语言、以结构化异常处理（Structured Exception Handling，SEH）为分发骨架的异常处理体系。

但 Windows NT 这一套机制几乎是“从天而降”的——Dave Cutler 天才般地重写了 NT 内核，抛弃了原有基于 DOS 的历史包袱，设计出了 `NTSTATUS` 和 SEH。它们的设计理念和实现方式与 Linux 的信号机制有着本质的不同。

## 在 Windows NT 诞生之前

在 NT 成为绝对主流之前，Microsoft 是从 MS-DOS、16 位 Windows（1.x–3.x）到 Windows 9x / Me 发展来的。这一路走来，异常处理机制本质上是在~~裸奔~~（无保护）和~~强兼~~（向下兼容）的夹缝中打补丁。

### MS-DOS：Abort, Retry, Fail?

MS-DOS 运行在无内存保护、无特权级隔离的 x86 16 位实模式（Real Mode）下，所有程序和内核共享同一块 1 MiB 地址空间且能直接修改，异常处理完全依赖 BIOS 和 DOS 的中断向量表（IVT）：

- **硬件与系统错误**：软盘未插入、磁盘坏道等会触发 `INT 24h`（Critical Error Handler），弹出经典的 `Abort, Retry, Fail?`。
- **程序终止**：`Ctrl+C` / `Ctrl+Break` 触发 `INT 22h` / `INT 23h`，直接粗暴地把控制权交回 `COMMAND.COM`，不清理内存，也不保证关闭文件句柄。
- **CPU 异常**：除零（`INT 00h`）或野指针会直接改写 DOS 内核甚至中断向量表，轻则死机，重则整机起飞。

### 16 位 Windows：Unrecoverable Application Error

Windows 3.0 起引入了保护模式，开始具备硬件段保护，但内核依旧架在 DOS 之上，且采用**协作式多任务**——应用必须主动调用 `GetMessage()` 让出 CPU，一旦在异常路径中卡死，整个桌面随之冻结。

当程序触发段越界或空指针访问时，系统既没有调用栈级的自救链条，也无法安全回收资源，只能弹出 UAE（Unrecoverable Application Error）对话框。即便强行关闭程序，共享内存往往已被污染，系统随时可能彻底崩溃。直到 Windows 3.1 引入 ToolHelp API，才允许调试器全局挂钩 `#GP`、`#PF` 等异常，但全局钩子依旧极其脆弱。

![UAE 对话框](/posts/uae.png)

> [!Tip] 稳定复现此 Bug
> 在 86Box 或其他虚拟机上安装 MS-DOS 5.0 和 Windows 3.0（注意版本，3.1 引入了 ToolHelp API，该 Bug 也随之修复）。在 MS-DOS 命令行下，用保护模式或 386 增强模式打开 Windows：`win /S` 或 `win /3`。
>
> 启动后，打开 File Explorer，然后在下面的窗口中打开一个文件夹；在打开的文件夹窗口中，点击左上角的 `-` 菜单按钮，按住不要松手；向上移动鼠标至完全离开菜单按钮，然后向下移动，注意要让轨迹自上而下穿过这个按钮；向下移动到 Next 选项，松手。
>
> 微软文档 KB71491 记录了这个完整的复现过程。

### Windows 9x：混合架构下的过渡

Windows 9x（95 / 98 / Me）是一个 *极具过渡色彩* 的混合体：底层（因为当年太多 16 位程序而实在没招了才）保留 16 位 DOS 兼容层，核心则新增了 32 位保护模式的虚拟机管理器（VMM）与 VxD 驱动。

- **表面一致的 SEH，没有 `NTSTATUS`**：Win9x 在 Win32 API 层面支持 `__try` / `__except`，并沿用了 `EXCEPTION_ACCESS_VIOLATION`（`0xC0000005`）等常量以保证二进制兼容，但底层并非 NT 内核，没有 `ntoskrnl.exe`，更没有真正的 `NTSTATUS` 体系。
- **脆弱的共享空间与 Win16Mutex**：所有 32 位程序共享部分系统地址空间（含 GDI / USER 关键结构），崩溃弹窗 *该程序执行了非法操作，即将关闭* 之后仍可能拖垮整个系统；如果线程在持有全局 16 位兼容锁（`Win16Mutex`）时触发异常弹窗，整个桌面会直接失去响应。
- **可尝试恢复的蓝屏**：Win9x 的蓝屏通常只是某个 VxD 或 VMM 组件出错，有时按任意键还能勉强继续；而 NT 内核的蓝屏（BSoD）则是内核主动停机保护，不可恢复。

![该程序执行了非法操作，即将关闭](/posts/win98crash.png)

> [!Note] SEH 语法
> 结构化异常处理 `__try` / `__except` 或 `__try` / `__finally` 在使用上和现代语言 `try` / `catch` 类似，但 `try-finally-statement` 没有 `catch`。使用 SEH，可以确保意外终止的程序中可以正确释放资源。

### 小结：WinNT 之前的演进

| 操作系统阶段 | 代表系统 | 运行模式与隔离性 | 异常处理机制 | 典型崩溃表现 |
| :-: | :-: | :-: | :-: | :-: |
| DOS 时代 | MS-DOS 1.0–6.22[^1] | 16 位实模式，**无**隔离 | BIOS / DOS 中断向量表 | `Abort, Retry, Fail?` |
| 16 位 Windows | Windows 3.0 / 3.1 | 16 位保护模式，共享地址空间 | 全局 ToolHelp 钩子，无栈展开 | UAE 对话框 |
| 混合过渡期 | Windows 9x / Me | 32 位 VMM + 16 位兼容层，部分共享 | VMM 驱动的 Win32 SEH | Crash 对话框 |

[^1]: 你也许见过 MS-DOS 7.x，但它们不是独立的系统，而是 Windows 9x 内置的 MS-DOS 方式。

## New Technology：NT 的诞生与设计哲学

> *Built on NT Technology*

如果你玩过 Windows 2000，一定在启动画面或“关于 Windows”里见过这句话（基于 NT 技术构建）。

1993 年，曾主导 DEC VAX / VMS 设计的 Dave Cutler 带领团队从零重写内核，发布了 **Windows NT 3.1**。微软痛下决心推翻重来的核心原因有三点：

1. **彻底摆脱 DOS 与 x86 绑定**：早期 Windows 与 MS-DOS 深度耦合且强依赖 x86 实模式 / 分段模型，无法满足企业级服务器对稳定性、安全隔离和多处理器（SMP）的需求。NT 从第一天起就瞄准**可移植性**（早期同时支持 x86、MIPS、Alpha、PowerPC，如今延伸到 x64 与 ARM64）。
2. **多子系统架构**：NT 内核（Executive + Kernel）本身不绑定单一 API，而是在其上并行承载 Win32、POSIX、OS/2 等多个环境子系统。
3. **统一且自描述的状态语言**：在 DOS / Win16 时代，BIOS、DOS、Win16 API 和各路驱动的错误码各自为政、语义冲突。借鉴 DEC VMS 的 32 位状态码设计，NT 引入了 `NTSTATUS`——用一套高度结构化的 32 位编码，统一贯穿内核、驱动、文件系统、系统调用乃至异常分发。

### 为什么 Windows 没有信号？

在 Linux / Unix 世界，除零、非法内存访问、`Ctrl+C`、进程终止都可以抽象成“内核向进程投递一个异步信号”。但 Windows NT 从架构层面放弃了这套模型，原因在于：

- **异步信号的重入陷阱（Async-Signal-Safety）**：POSIX 信号可以在**任意指令边界**打断线程并跳转到用户态 Handler。此时程序可能正持有堆锁或处于库函数中间状态，因此在信号处理函数里调用 `malloc`、`printf` 等非异步信号安全函数极易导致死锁或内存损坏。
- **同步异常与异步事件彻底解耦**：
  - 对于 **同步执行期错误**（如空指针解引用、除零、非法指令），它们严格隶属于当前线程的当前指令，Windows 将其交由线程调用栈上的 SEH 与进程级的 **VEH（向量化异常处理）** 同步分发，天然支持栈展开（Stack Unwinding）与资源清理（`__finally`）。
  - 对于 **异步外部事件**（如 I/O 完成、控制台 `Ctrl+C`、窗口关闭、进程终止），NT 基于**对象与句柄模型**分别提供了更可控的机制：Event / Semaphore、APC（异步过程调用）、IOCP（I/O 完成端口）、窗口消息队列以及专用控制回调，避免粗暴打断任意执行流。

> [!Note] 那 Windows 上的 `signal()` 是怎么回事？
> MSVC 的 C 运行时库（CRT）出于 ISO C 标准兼容性确实实现了 `signal()`，但它并非内核原生机制，底层只是对 SEH 过滤器（捕获 `SIGSEGV`、`SIGFPE` 等）和控制台回调（`SetConsoleCtrlHandler` 处理 `SIGINT`）的一层薄封装，能力和 POSIX 信号相去甚远。

#### Linux 常见信号与 Windows 机制对照

| Linux 信号 | 典型触发场景 | Windows 对应机制 / `NTSTATUS` |
| :-: | :-: | :-: |
| `SIGSEGV` | 非法内存访问、空指针解引用 | SEH 异常 `STATUS_ACCESS_VIOLATION`（`0xC0000005`） |
| `SIGFPE` | 整数除零、浮点异常 | `STATUS_INTEGER_DIVIDE_BY_ZERO`（`0xC0000094`） / `STATUS_FLOAT_*` |
| `SIGILL` | 执行非法或特权指令 | `STATUS_ILLEGAL_INSTRUCTION`（`0xC000001D`） / `STATUS_PRIVILEGED_INSTRUCTION` |
| `SIGTRAP` | 调试断点（`int 3`）、单步跟踪 | `STATUS_BREAKPOINT`（`0x80000003`） / `STATUS_SINGLE_STEP`（`0x80000004`） |
| `SIGABRT` | 断言失败、运行时主动中止 | `abort()` / `__fastfail()` / `STATUS_FATAL_APP_EXIT`（`0x40000015`） |
| `SIGINT` | 终端按下 `Ctrl+C` | 控制台回调 `SetConsoleCtrlHandler`（`CTRL_C_EVENT`） |
| `SIGTERM` | 请求进程优雅退出 | GUI 发送 `WM_CLOSE` / `WM_QUIT`；控制台发送 `CTRL_BREAK_EVENT` 等事件 |
| `SIGKILL` | 强制立即终止进程（不可捕获） | `TerminateProcess()`（内核直接销毁进程，用户态无法拦截） |
| `SIGPIPE` | 向已关闭读端的管道写入 | 系统调用直接返回错误 `STATUS_PIPE_BROKEN` / `ERROR_BROKEN_PIPE`，不中断进程 |
| `SIGALRM` | 定时器到期 | Waitable Timer（`CreateWaitableTimer`）、线程池定时器或窗口 `SetTimer` |

## 核心主角：深入剖析 `NTSTATUS`

如果说 SEH 是 Windows 异常处理的“血管”，那 `NTSTATUS` 就是其中流动的“血液”。它定义在 `<ntdef.h>` / `<ntstatus.h>` 中，本质是一个 `LONG`（32 位有符号整数），但不同于 Linux 的 `errno` 或信号编号只是平铺的整数，`NTSTATUS` 是一个**高度结构化的 32 位位域（Bitfield）**。

### 32 位位域结构

从最高位（Bit 31）到最低位（Bit 0），`NTSTATUS` 被划分为 5 个字段：

```text
 31 30 29 28 27                   16 15                             0
+--+--+--+--+-----------------------+-------------------------------+
|Sev  | C| N|       Facility        |             Code              |
+--+--+--+--+-----------------------+-------------------------------+
  2b   1b 1b          12b                          16b
```

| 位范围 | 宽度 | 字段名 | 含义与取值说明 |
| :-: | :-: | :-: | :- |
| **31–30** | 2 bit | **Severity（严重性）** | `00` = Success（成功，前缀 `0x0`）`01` = Informational（信息，前缀 `0x4`）`10` = Warning（警告，前缀 `0x8`）`11` = Error（错误，前缀 `0xC`） |
| **29** | 1 bit | **Customer（客户位）** | `0` = 微软系统定义；`1` = 第三方驱动或应用程序自定义，避免与系统码冲突 |
| **28** | 1 bit | **Reserved（保留位 `N`）** | 在 `NTSTATUS` 中**必须为 `0`**；用于与封装了 `NTSTATUS` 的 `HRESULT` 区分 |
| **27–16** | 12 bit | **Facility（设施码）** | 标识状态码归属的子系统或组件，如 `0x000`（系统内核默认）、`0x001`（Debugger）、`0x002`（RPC Runtime）、`0x007`（Win32）、`0x00A`（Security）等 |
| **15–0** | 16 bit | **Code（状态码）** | 该 Facility 下的具体错误或异常编号（0x0000–0xFFFF） |

仅凭最高 4 位（第一个十六进制数字），就能一眼判断一个系统定义 `NTSTATUS` 的性质：

- **`0x0xxxxxxx`**：成功（例如 `0x00000000` `STATUS_SUCCESS`、`0x00000103` `STATUS_PENDING`）
- **`0x4xxxxxxx`**：信息（例如 `0x40000015` `STATUS_FATAL_APP_EXIT`）
- **`0x8xxxxxxx`**：警告（例如 `0x80000003` `STATUS_BREAKPOINT`、`0x80000005` `STATUS_BUFFER_OVERFLOW`）
- **`0xCxxxxxxx`**：错误（绝大多数崩溃代码都以 `0xC000` 开头！）

> [!Tip] 为什么崩溃码几乎全是 `0xC000xxxx`？
> 以最经典的内存访问冲突 `0xC0000005`（`STATUS_ACCESS_VIOLATION`）为例，拆开二进制一看便知：
>
> - `31–30` = `11`（Error）
> - `29` = `0`（Microsoft 定义）
> - `28` = `0`（保留位）
> - `27–16` = `0x000`（NT 内核核心子系统）
> - `15–0` = `0x0005`（具体编号 5）
>
> 合起来正好是 `0xC0000005`。下次在事件查看器或蓝屏界面看到 `0xC000xxxx`，不用查文档就已经知道它是一个“微软内核定义的严重错误”。

这是一个极其优雅的设计！试想一下，假如你在 Linux 中看到一个 `errno` 值为 `5`，你必须查表才能知道它是 `EIO`（I/O 错误）；而在 Windows 中看到 `0xC0000005`，你只要看前四位就知道它是一个严重错误，且属于 NT 内核的异常。

### 常见 `NTSTATUS` 速查

| 状态码 | 宏名称 | 典型含义 |
| :-: | :- | :- |
| `0x00000000` | `STATUS_SUCCESS` | 操作成功完成 |
| `0x00000103` | `STATUS_PENDING` | 异步 I/O 请求已入队，尚未完成 |
| `0x80000003` | `STATUS_BREAKPOINT` | 命中软件断点（如 `int 3` / `__debugbreak()`） |
| `0x80000005` | `STATUS_BUFFER_OVERFLOW` | 提供的缓冲区太小，但已填入部分数据（注意是 Warning 而非 Error） |
| `0xC0000005` | `STATUS_ACCESS_VIOLATION` | 非法内存读 / 写 / 执行（最常见的程序崩溃原因） |
| `0xC0000008` | `STATUS_INVALID_HANDLE` | 使用了无效或已关闭的内核对象句柄 |
| `0xC000001D` | `STATUS_ILLEGAL_INSTRUCTION` | CPU 遇到未定义或不支持的机器指令 |
| `0xC0000094` | `STATUS_INTEGER_DIVIDE_BY_ZERO` | 整数除零 |
| `0xC00000FD` | `STATUS_STACK_OVERFLOW` | 线程栈耗尽（如无限递归） |
| `0xC0000135` | `STATUS_DLL_NOT_FOUND` | 进程启动时缺少必需的动态链接库 |
| `0xC0000409` | `STATUS_STACK_BUFFER_OVERRUN` | 触发 `/GS` 栈 Cookie 校验或 `__fastfail` 安全快速失败（无法被 SEH 捕获） |

### 判定宏

微软在 `<ntdef.h>` 中提供了四个经典宏用于判断 `NTSTATUS` 的严重级别：

```c
#define NT_SUCCESS(Status)      (((NTSTATUS)(Status)) >= 0)
#define NT_INFORMATION(Status)  ((((ULONG)(Status)) >> 30) == 1)
#define NT_WARNING(Status)      ((((ULONG)(Status)) >> 30) == 2)
#define NT_ERROR(Status)        ((((ULONG)(Status)) >> 30) == 3)
```

这里藏着两个 Windows 开发中非常经典的细节：

1. **`NT_SUCCESS` 看的是符号位（Bit 31）**：因为 `NTSTATUS` 是有符号 32 位整数，`>= 0` 意味着 Bit 31 为 `0`，也就是同时包含了 **Success（`00`）** 和 **Informational（`01`）**。
2. **`!NT_SUCCESS(s)` 不等价于 `NT_ERROR(s)`**：当状态码是 **Warning（`10`，如 `STATUS_BUFFER_OVERFLOW`）** 时，Bit 31 为 `1`，`NT_SUCCESS` 返回假，但 `NT_ERROR` 也返回假！写驱动或调用 Native API（`Nt*` / `Zw*`）时，如果需要区分“缓冲区不足可以扩容重试”与“真正失败”，不能只用 `NT_ERROR`。

### Windows 错误码演化：NTSTATUS、Win32 Error 与 HRESULT

`NTSTATUS`、`GetLastError()` 返回的 Win32 错误码、以及 COM / WinRT 里的 `HRESULT`。实际上，**`NTSTATUS` 位于整条链路的最底层**，另外两者都是对它的映射或包装：

```mermaid
flowchart LR
    A["内核态 / Native API<br/>NTSTATUS (如 0xC0000022)"] -->|"RtlNtStatusToDosError()"| B["Win32 子系统<br/>Win32 Error (如 ERROR_ACCESS_DENIED = 5)"]
    A -->|"HRESULT_FROM_NT()<br/>置 Bit 28 = 1"| C["COM / WinRT<br/>HRESULT (0xD0000022)"]
    B -->|"HRESULT_FROM_WIN32()<br/>Facility = 7"| C2["COM / WinRT<br/>HRESULT (0x80070005)"]
```

- **`NTSTATUS` - Win32 错误码**：用户态调用 `CreateFile` 等 Win32 API 时，底层实际通过 `ntdll.dll` 陷入内核调用 `NtCreateFile` 并返回 `NTSTATUS`。如果失败，Win32 封装层会调用 `RtlNtStatusToDosError()` 将其转为 Win32 错误码存入线程的 TEB（Thread Environment Block），供应用通过 `GetLastError()` 读取。注意这是一个**多对一的有损映射**——多个细分 `NTSTATUS` 可能被折叠成同一个 Win32 错误码。
- **`NTSTATUS` - `HRESULT`**：`HRESULT_FROM_NT(status)` 的实现极其巧妙，仅仅是将 `status` 与 `FACILITY_NT_BIT`（`0x10000000`）按位或——也就是把上文提到的**第 28 位保留位 `N` 置为 `1`**。这样一来，`HRESULT` 就能**无损**承载任意 `NTSTATUS`，且绝不会与普通的 COM `HRESULT` 冲突。这正是 `NTSTATUS` 专门留出第 28 位的原因。
- **Win32 错误码 - `HRESULT`**：通过 `HRESULT_FROM_WIN32(err)` 封装，将 Severity 设为 `1`、Facility 设为 `FACILITY_WIN32`（`0x007`），于是就得到了常见的 `0x8007xxxx`（例如 `ERROR_ACCESS_DENIED = 5` 变成 `0x80070005`）。

## 当异常发生时，Windows 内核在干什么

了解了 `NTSTATUS`，我们再来看一次真实的异常是如何被内核捕获并分发的。仍然以最经典的 `0xC0000005`（`STATUS_ACCESS_VIOLATION`）为例：

1. **CPU 捕获陷阱**：程序试图访问无效内存地址，CPU 触发硬件异常（Page Fault `#PF` 或 General Protection `#GP`），硬件自动切换到内核态并跳入陷阱处理程序（如 `KiTrap0E`）。
2. **构建异常现场**：内核将硬件异常翻译为对应的 `NTSTATUS`（`STATUS_ACCESS_VIOLATION`），构造 `EXCEPTION_RECORD`（其中 `ExceptionCode` 字段直接存放该 `NTSTATUS`，并附带异常地址和读写参数）以及 `CONTEXT`（完整的 CPU 寄存器快照）。
3. **第一次分发（First-Chance）**：内核函数 `KiDispatchException` 先把机会交给**调试器**（如果附加了调试器，这就是你在 WinDbg 里看到的 *First-chance exception*）。若调试器放行，对于用户态异常，内核会通过 `KiUserExceptionDispatcher` 回到用户态，依次调用进程级的 **VEH（向量化异常处理）** 和沿当前线程调用栈向上查找 **SEH 链表**（x86 上位于 `fs:[0]`，x64 上改为基于 PE `.pdata` 表的无开销表驱动展开），寻找愿意接管的异常处理器。
4. **第二次分发（Second-Chance）**：如果所有用户态异常处理器都没有接管，异常再次落回内核进行第二次分发——先再次通知调试器（*Second-chance exception*），若仍无人处理，则交由 **Windows 错误报告（WER）** 生成转储文件（Dump）并终止进程。
5. **内核态未捕获直接 BSoD**：如果异常本身发生在内核态（Ring 0）且未被内核的 `__try / __except` 捕获，系统无法安全继续运行，内核会直接调用 `KeBugCheckEx` 触发蓝屏死机（BSoD），屏幕上显示的停机代码与参数里往往就能看到罪魁祸首的 `NTSTATUS`。

## 上手调试

构造一个空指针解引用的程序，使用 MSVC 扩展的 `__try` / `__except` 捕获异常并打印对应的 `NTSTATUS`（即 `ExceptionCode`）：

```c
#include <stdio.h>
#include <windows.h>

int main(void) {
    __try {
        int *p = NULL;
        *p = 42; // 触发 STATUS_ACCESS_VIOLATION (0xC0000005)
    }
    __except (EXCEPTION_EXECUTE_HANDLER) {
        printf("捕获到异常: 0x%08lX\n", GetExceptionCode());
    }
    return 0;
}
```

你也可以去掉 `__try` / `__except` 让程序正常崩溃，用 **WinDbg**（可在 Microsoft Store 直接安装）运行程序或打开生成的 `.dmp` 转储文件：

- 观察控制台输出的 `First chance exception` 与 `Second chance exception` 日志；
- 使用 `!error 0xC0000005` 直接解析 `NTSTATUS` 及其对应的 Win32 错误码；
- 使用 `!analyze -v` 查看完整的异常记录（`EXCEPTION_RECORD`）、调用栈和触发指令。
