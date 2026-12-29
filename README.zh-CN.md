<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/dark/header.svg" /><img src="./assets/light/header.svg" width="100%" alt="1 个人，6 个 agent，0 个会" /></picture>

### Theo Xia（夏天的爱人）

前 TikTok。iOS、Rust、agent。在做 agent-build / agent-quay / agent-verify。

[邮箱](mailto:xiatian_672@163.com) · [X](https://x.com/tao56350) · [LinkedIn](https://www.linkedin.com/in/theo-xia/) · [掘金](https://juejin.cn/user/1478207347111613) · 迪拜 · [English](./README.md)

</div>

<br/>

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/dark/upstream.svg" /><img src="./assets/light/upstream.svg" width="100%" alt="上游贡献" /></picture>

合入我依赖的上游项目：

- **[swiftlang/swift-build](https://github.com/swiftlang/swift-build/pull/2000)**：提取 SPI 文档时给 swiftc 传 `-include-spi-symbols`
- **[mozilla/uniffi-rs](https://github.com/mozilla/uniffi-rs/pull/3079)**：修复 Swift 6 语言模式下 futures 测试的死锁
- **callstack/agent-device**：给 coding agent 设备层的 4 个修复：[#4695](https://github.com/callstack/agent-device/pull/4695) · [#4696](https://github.com/callstack/agent-device/pull/4696) · [#4698](https://github.com/callstack/agent-device/pull/4698) · [#4699](https://github.com/callstack/agent-device/pull/4699)
- **[alichtman/shallow-backup](https://github.com/alichtman/shallow-backup/pull/350)**：支持自定义配置路径

<br/>

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/dark/built.svg" /><img src="./assets/light/built.svg" width="100%" alt="作品" /></picture>

编译、排队、验证：让 AI agent 把一个 iOS App 从编译走到验证结果的三件工具。

<p align="center"><a href="https://github.com/xiatiandeairen/agent-build"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/dark/card-agent-build.svg" /><img src="./assets/light/card-agent-build.svg" width="32%" alt="agent-build" /></picture></a> <a href="https://github.com/xiatiandeairen/agent-quay"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/dark/card-agent-quay.svg" /><img src="./assets/light/card-agent-quay.svg" width="32%" alt="agent-quay" /></picture></a> <a href="https://github.com/xiatiandeairen/agent-verify"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/dark/card-agent-verify.svg" /><img src="./assets/light/card-agent-verify.svg" width="32%" alt="agent-verify" /></picture></a></p>

- **[agent-build](https://github.com/xiatiandeairen/agent-build)** · Rust：多个 agent 在多个 worktree 里干活时的快速 Xcode 和 Cargo 编译，每个项目一个构建槽，缓存不丢。
- **[agent-quay](https://github.com/xiatiandeairen/agent-quay)** · Rust：本机的排队和设备出借，重命令轮流跑，模拟器、真机和测试账号一次只借给一个 agent。
- **[agent-verify](https://github.com/xiatiandeairen/agent-verify)** · Rust：项目要守的规则各配一个检查，agent 逐条执行，`av` 命令登记每个结果和证据，经独立审视后出报告。

<br/>

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/dark/more.svg" /><img src="./assets/light/more.svg" width="100%" alt="更多" /></picture>

- **[agent-deputy](https://github.com/xiatiandeairen/agent-deputy)**：把一个编码任务从摸底做到带证据的交付，影响大的先问你。
- **[agent-sign](https://github.com/xiatiandeairen/agent-sign)**：每次改动一份记录，动手前你批准，做完对照结果检查。
- **[agent-context](https://github.com/xiatiandeairen/agent-context)**：维护 agent 做决定前要读的文档：`AGENTS.md`、否掉的方案、别人依赖的接口。
- **[agent-operate](https://github.com/xiatiandeairen/agent-operate)**：一口气做完一整段界面操作：网页、iPhone 和模拟器、Mac App。
- **[agent-yield](https://github.com/xiatiandeairen/agent-yield)**：让 agent 和你轮流用同一台 Mac，你一碰它就让出来。
- **[agent-craft](https://github.com/xiatiandeairen/agent-craft)**：写和改 skill，从一次做砸的会话出发。
- **[ui-spec](https://github.com/xiatiandeairen/ui-spec)**：说出界面哪里不对劲，从它画的几版里挑，得到可点的原型和规格。
- **[pass-the-ball](https://github.com/xiatiandeairen/pass-the-ball)**：在共享的 claude.ai 文档里把事项交给同事，轮到你时提醒你。

<br/>

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/dark/footer.svg" /><img src="./assets/light/footer.svg" width="100%" alt="Ship it." /></picture>

<div align="center">

[邮箱](mailto:xiatian_672@163.com) · [X](https://x.com/tao56350) · [LinkedIn](https://www.linkedin.com/in/theo-xia/) · [掘金](https://juejin.cn/user/1478207347111613)

</div>
