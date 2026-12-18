# MEGUMI Worlds

在浏览器里改一份世界工程，或把相同文件交给引擎和评测工具。作品包含规则、角色决策条件和展示文字。评分方法由评测者另定。

| 工程 | 试玩 | 改编 | Benchmark |
| --- | --- | --- | --- |
| [一库银，两封急报](worlds/court.json) · 五席争用两封银票 | [执掌朝局](https://qy-777.github.io/megumi-lab/preview/create/?demo=court&mode=play) | [修改预算与问责](https://qy-777.github.io/megumi-lab/preview/create/?demo=court&mode=edit) | [五席换策](https://qy-777.github.io/megumi-benchmark/#world/court) |
| [我们本来不会认识](worlds/signal.json) · 四个人，四个傍晚 | [选择去处](https://qy-777.github.io/megumi-lab/preview/create/?demo=signal&mode=play) | [修改相遇条件](https://qy-777.github.io/megumi-lab/preview/create/?demo=signal&mode=edit) | [四席换策](https://qy-777.github.io/megumi-benchmark/#world/signal) |

## 从自己的作品开始

1. 在 [工坊](https://qy-777.github.io/megumi-lab/preview/create/) 里从空白创建或改编，指定一个角色由你控制，给其他角色设置行为和目标。
2. 换两个角色试玩，分别检查能收到哪些消息、能花什么、能否回应。导出工程 JSON，再用「打开文件」试一次。
3. 提交一个 worlds/ 下的英文小写字母或数字文件名，在 [catalog.json](catalog.json) 登记 id、标题和文件原始字节的 SHA-256。保留角色标识和顺序。提交时说明一次能观察到差异的选择。

**公开包人人可下载。** 私有观测只约束对局内的角色。不要放入密钥、真实隐私、评测答案、可执行代码或无权再分发的素材。

## 复核同一局

安装本版 [SDK 候选 wheel](https://github.com/qy-777/megumi/releases/tag/engine-v2.0.0rc14) 后，在本仓根目录执行 `python verify.py`。校验器核对目录摘要，编译世界，运行角色策略并复核重放。产品消费时固定仓库提交与内容摘要。物理结果还取决于 SDK 版本、种子与实际行动。

[引擎](https://github.com/qy-777/megumi) · [Lab](https://github.com/qy-777/megumi-lab) · [Benchmark](https://github.com/qy-777/megumi-benchmark)
