<p align="center">
  <img src="docs/images/banner.png" alt="Embodied AI Insights：具身智能企业的 GitHub 开源月报，图为人形、四足与轮足机器人" width="100%">
</p>

<p align="center">
  <b>中文</b> | <a href="README_en.md">English</a>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-CC%20BY%204.0-2f6feb" alt="License: CC BY 4.0"></a>
  <a href="monthly-report/2026-11/README.md"><img src="https://img.shields.io/badge/%E6%9C%80%E6%96%B0%E4%B8%80%E6%9C%9F-2026--11-2f6feb" alt="最新一期 2026-11"></a>
  <a href="https://github.com/limxdynamics/embodied-ai-insights/releases/download/2026-11/embodied-ai-insights-2026-11.pdf"><img src="https://img.shields.io/badge/%E4%B8%8B%E8%BD%BD-%E6%9C%AC%E6%9C%9F%20PDF-D9342B" alt="下载本期 PDF"></a>
  <img src="https://img.shields.io/badge/%E6%95%B0%E6%8D%AE-GitHub%20REST%20API-2f6feb" alt="数据：GitHub REST API">
  <img src="https://img.shields.io/badge/%E8%BF%BD%E8%B8%AA-13%20%E5%AE%B6%E4%BC%81%E4%B8%9A-2f6feb" alt="追踪 13 家企业">
  <a href="https://github.com/limxdynamics/limxdynamics/blob/main/doc/wechat_qr.png"><img src="https://img.shields.io/badge/%E5%BE%AE%E4%BF%A1-%E5%BC%80%E5%8F%91%E8%80%85%E7%A4%BE%E5%8C%BA-07C160?logo=wechat&logoColor=white" alt="微信开发者社区"></a>
</p>
<p align="center"><sub>合作采购请联系 <a href="mailto:opensource@limxdynamics.com">opensource@limxdynamics.com</a></sub></p>

# Embodied AI Insights

具身智能开源生态观察。基于 GitHub 公开数据，持续追踪机器人与具身智能领域的开源项目、社区动态与行业趋势。

由 [LimX Dynamics](https://github.com/limxdynamics) 开源团队维护。

## 栏目

### 开源月报

每月统计主要具身智能企业在 GitHub 上的开源动态：star 与 fork 增长、社区活跃度、热门项目与新开源项目，并总结当月行业趋势。

| 期数 | 核心看点 |
| --- | --- |
| [2026 年 11 月](monthly-report/2026-11/README.md) | 关注集中在没买机器也能用的仓库：仿真平台 genie_sim 一个占 28%；只服务已购用户的灵巧手配套几乎没有 star；用户在等新机型的关节参数、CAD 等资料 |
| [2026 年 10 月](monthly-report/2026-10/README.md) | 论文代码起量最快，但 VLA 热度退得也快；57% 的新增 star 来自老仓库；用户最常拿去用的是仿真、训练与 SDK（本期起改版） |
| [2026 年 9 月](monthly-report/2026-09/README.md) | 基础模型成为开源增长主力；人形控制走向"动作数据 + 通用框架"；新仓库需配合宣发才能获得关注 |

### 专题文章

即将上线。

## 覆盖范围

目前追踪 13 家企业的 GitHub 组织：国内 9 家，国外 4 家。

| 企业 | GitHub | 采集起始 |
| --- | --- | --- |
| 宇树科技 Unitree | [unitreerobotics](https://github.com/unitreerobotics) | 2026-08-28 |
| 智元机器人 AgiBot | [AgibotTech](https://github.com/AgibotTech) | 2026-08-28 |
| 逐际动力 LimX Dynamics | [limxdynamics](https://github.com/limxdynamics)、[FluxVLA](https://github.com/FluxVLA) | 2026-07-27 |
| 云深处 DeepRobotics | [DeepRoboticsLab](https://github.com/DeepRoboticsLab) | 2026-08-28 |
| 星海图 Galaxea | [OpenGalaxea](https://github.com/OpenGalaxea) | 2026-08-28 |
| 星动纪元 RobotEra | [roboterax](https://github.com/roboterax) | 2026-08-28 |
| 傅利叶 Fourier | [FFTAI](https://github.com/FFTAI) | 2026-08-28 |
| 松延动力 PNDbotics | [pndbotics](https://github.com/pndbotics) | 2026-08-28 |
| 乐聚 Leju | [LejuRobotics](https://github.com/LejuRobotics) | 2026-10-30 |
| ANYbotics | [ANYbotics](https://github.com/ANYbotics) | 2026-08-28 |
| Boston Dynamics | [boston-dynamics](https://github.com/boston-dynamics) | 2026-11-11 |
| PAL Robotics | [pal-robotics](https://github.com/pal-robotics) | 2026-11-11 |
| HELLO ROBOT | [hello-robot](https://github.com/hello-robot) | 2026-11-11 |

2026-11-11 新增的三家自该日起采集，2026 年 11 月月报起纳入跨企业比较。

国外的人形机器人公司基本没有公开仓库：Figure、Apptronik、NEURA、Sanctuary 在 GitHub 上没有组织或组织为空，1X 与 Agility 各只有 1 个仓库、2024 年后不再更新。所以国外这边纳入的是有开源 SDK 传统的整机厂——ANYbotics、Boston Dynamics、PAL Robotics、HELLO ROBOT。

覆盖范围会随行业发展调整，欢迎通过 issue 推荐值得追踪的组织或项目。

## 数据说明

- **来源**：全部数据来自 [GitHub REST API](https://docs.github.com/en/rest) 提供的公开信息，每日采集存档。
- **统计周期**：按北京时间自然月统计。
- **数据公开**：汇总数据（CSV）暂未上线，敬请期待。
- **局限**：star、fork 等指标反映的是关注度，不等于实际使用量；issue 与 PR 统计未区分企业内部与外部贡献者。各期具体口径见对应月报。
- **利益披露**：月报由被追踪企业之一 LimX 撰写。跨企业排名只采用所有企业都可获得的同口径公开数据，详见各期月报的"数据口径与披露"。

## 引用与许可

本仓库的文章与数据采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh-hans) 许可，欢迎转载和引用，请注明出处：

> LimX Dynamics, Embodied AI Insights, https://github.com/limxdynamics/embodied-ai-insights

首页图中的机器人模型来源与许可见 [docs/images/CREDITS.md](docs/images/CREDITS.md)。

## 反馈

发现数据错误或有建议，欢迎提交 [issue](https://github.com/limxdynamics/embodied-ai-insights/issues)。
