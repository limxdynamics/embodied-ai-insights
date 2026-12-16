<p align="center">
  <img src="images/cover-2026-11.png" alt="具身智能开源观察 2026 年 11 月：关注集中在没买机器也能用的仓库" width="100%">
</p>

<p align="center">
  <b>中文</b> | <a href="README_en.md">English</a>
</p>

# 具身智能开源观察 · 2026 年 11 月

<sub>PDF 版：[中文](https://github.com/limxdynamics/embodied-ai-insights/releases/download/2026-11/embodied-ai-insights-2026-11.pdf) · [English](https://github.com/limxdynamics/embodied-ai-insights/releases/download/2026-11/embodied-ai-insights-2026-11-en.pdf)</sub>

<sub>本报告由 LimX 团队撰写，数据来自 GitHub 公开 API 每日采集存档，口径与利益披露见[文末](#数据口径与披露)。</sub>

## 本月速览

1. **行业**：10 家合计 +1,340 star，增速 3.1%
   - 10 月底总量约 4.3 万；不算本月新纳入的乐聚是 +1,334，比 10 月（1,292）略多
   - 新 fork 242，比 10 月少 14%
2. **企业**：宇树 +615 第一；智元 +470 第二（靠 genie_sim，10 月第三）；LimX +98 第三
3. **涨的**：不需要专门硬件就能用的仓库，智元仿真平台 genie_sim 一个就占 28%
4. **不涨的**：新公开的 17 个仓库合计 73 star，其中 8 个灵巧手和夹爪配套只有 3 star
5. **需求**：宇树 23 个用户提问里 8 个关于新机型，多数在问关节参数、CAD 等机型资料

## 各家 star 一览

![11 月 star 净增与增速](images/star-growth-by-company-2026-11.png)

> LimX 98 = 主账号 53 + FluxVLA 45。ANYbotics 11 月有 75 个仓库未再采到（74 个于 11-17 归档），按最后一次采到的数值计，见[文末口径](#数据口径与披露)。

## 赛道 star 一览

![赛道 star 一览](images/star-by-category-2026-11.png)

## 本月趋势

### 1. 涨得最多的仓库，都不需要专门的硬件

智元 [genie_sim](https://github.com/AgibotTech/genie_sim) 11 月 +376，占 10 家总增量的 28%，月底还在加速。它是一年半前开源的仿真平台，11 月的两个版本都在补评测：v3.5.0（11-03）新增精细操作、灵巧手、全身协调、跨本体四类评测任务和 25 个沙盒场景，并直接对接评测平台 RoboColiseum 的四个榜单，本地跑通就能提交排名；v3.6.0（11-16）锁定依赖、换上专用镜像，让评测结果可复现。当月还合并了 6 个 PR，其中有外部开发者修复评分规则。

![genie_sim 与 VPP2 每周新增 star](images/genie-sim-vs-vpp2-2026-11.png)

对照是星动纪元 10 月的论文代码 VPP2：首月 +347，11 月只剩 +47，而且一周比一周少。

第二名宇树 [Qmini](https://github.com/unitreerobotics/Qmini) 同样不用买整机：它是 2025 年 6 月开源的 3D 打印双足机器人，自己打印、配上电机就能做。它一年多没有更新，11 月仍 +136，新 fork 23 个；9、10 月分别只有 +19 和 +12，新 fork 合计 5 个。增长从 11-04 开始，三天 +50，之后仍保持每天约 3 个；同期宇树其他仓库没有异常，时间上与社交媒体上的一次传播吻合。

**启示**：论文代码的热度往往是一次性的；能让人拿自己的方案上去比（genie_sim），或者自己动手做出来（Qmini）的仓库，关注能持续。被外部内容带火时，配套资料齐全（Qmini 有物料清单、STEP 文件和组装教程）才能把关注留住。

### 2. 反过来，不涨的多是买了硬件才能用的

这里比较的是关注度，不是价值。老仓库占了 81% 的新增 star（10 月为 57%），宇树高达 87%。新公开的 17 个仓库合计只有 73 star，差别出在受众：8 个灵巧手和夹爪配套（智元 7 个、星动纪元 1 个）合计 3 star；其余 9 个拿到 70 star，最多的是智元的论文代码 LIFE（25），宇树 R1-7A 遥操作、云深处 s10-piper-sdk 和 awesome-limx 各 11。

![11 月新增 star 的仓库来源](images/star-sources-by-repo-2026-11.png)

智元这个月的发布也集中在灵巧手上：11 月 10 家共有 27 个版本发布，其中 25 个来自智元，22 个属于灵巧手和数据手套产品线（OmniHand、OmniGlove 的 SDK、工具、固件和模型）。

这些仓库 star 很少，但不等于没人用：这条产品线 11 月发布的版本，附带的安装包共被下载 117 次（其中数据手套工具 87 次），远多于 star；同时当月 0 个 issue、3 个 fork，用户下载使用，却很少在 GitHub 上互动。

同样是灵巧手，结果和趋势 1 相反，区别在于谁能用：genie_sim 里的灵巧手（魔方）评测任务不需要硬件，任何人都能跑；OmniHand、OmniGlove 的 SDK、固件和工具，主要是给买了这款手的用户用的。

**启示**：star 反映的是能用上的人有多少。硬件配套仓库主要服务已购用户，star 衡量不了它的价值，更适合看下载量和用户提问；想扩大关注，要配上不依赖硬件也能用的部分，例如仿真模型、评测任务和示例数据。

### 3. 能用上的人，在等新机型的资料

再看已经在用的人。新 fork 的分布和 10 月一致：RL 训练最多，其次是 SDK、ROS、遥操作和部署。

| 类别 | fork 最多的仓库（11 月新 fork） | 合计 | 占比 |
| --- | --- | ---: | ---: |
| RL 训练 | unitree_rl_mjlab 17、unitree_rl_lab 14、unitree_mujoco 10、unitree_rl_gym 10、rl_training 6 | 68 | 28% |
| 工具 / 其他 | Qmini 23、LeTools-Learning 4、agibot_D1_Edu-Ultra 3 | 45 | 19% |
| VLA / 世界模型 | FluxVLA 7、video-prediction-policy-2 5、FluxHermes 4、unifolm-wla 3 | 28 | 12% |
| 遥操作 / 数据采集 | xr_teleoperate 16、unitree_lerobot 3 | 20 | 8% |
| SDK / 驱动 | unitree_sdk2_python 6、unitree_sdk2 3、agilink_omnihand_sdk 3 | 20 | 8% |
| ROS 集成 | unitree_ros2 8、unitree_ros 7 | 19 | 8% |
| 部署 / 上机 | sdk_deploy 5、agibot_x1_infer 3、Lite3_rl_deploy 3 | 11 | 5% |
| 其余 6 类 | 仿真平台 11（genie_sim 9）、感知 / SLAM 9、机器人模型 6 等 | 31 | 13% |

宇树 23 个用户提问里，8 个关于新机型：R1 / R1-7A 6 个、G1-D 2 个。R1 的 6 个里，4 个在问机型资料（关节限位与力矩、头部 CAD、踝关节的指令定义、头部相机取流），2 个在问遥操作支持；和 10 月 H2、R1 的适配提问是同一类需求。

**启示**：新机型发布时，除了仿真、训练和 SDK，关节参数、CAD 和接口定义这类机型资料也要同步公开。

### 本月判断

11 月的关注集中在没买机器的人也能用上的仓库：仿真评测、RL 训练、SDK，以及可以自己动手做的 Qmini；只服务已购用户的硬件配套，star 和讨论都很少，尽管有人在下载使用。我们的判断是：这个阶段，一个开源仓库能拿到多少关注，主要取决于没买机器的人能不能用上它。硬件配套仍然必要，但衡量它要看下载量和用户提问，而不是 star。

## 本月数据

### 增长榜 Top 14

![增长榜 Top 14](images/top-repos-2026-11.png)

### 社区活跃度（10 月 → 11 月）

![社区活跃度：10 月与 11 月对比](images/community-activity-2026-11.png)

### 提问响应

| 企业 | 11 月用户提问 | 有评论 | 已关闭 | 历史累计未关闭 issue |
| --- | ---: | ---: | ---: | ---: |
| 宇树 | 23 | 7 | 1 | 820 |
| 智元 | 7 | 5 | 2 | 157 |
| LimX（含 FluxVLA） | 3 | 2 | 0 | 16 |
| 星海图 | 3 | 0 | 0 | 34 |
| 星动纪元 | 2 | 0 | 1 | 34 |
| 云深处 | 1 | 1 | 0 | 20 |
| ANYbotics | 1 | 0 | 0 | 267 |

> 宇树的数字不含第三方账号 PHM-Audit 提交的 1 个模型核查类 issue，它不是用户提问。

### 版本发布

- **智元**（25 个）
  - 仿真平台：genie_sim v3.5.0（11-03）、v3.6.0（11-16）
  - 灵巧手 OmniHand（15 个）：agilink_omnihand_sdk v1.1.11 / v1.1.12，以及工具、固件和模型的更新
  - 数据手套 OmniGlove（7 个）：agilink_omniglove_sdk v1.0.0 / v1.0.1，agilink_omniglove_toolbox v0.2.8 ~ v1.0.3
  - 其他：IsaacCapture 1 个
- **宇树**（2 个）
  - 机械臂：D2-Arm v1.0.0（11-09）
  - 仿真：unitree_sim_isaaclab 发布适配 Isaac Sim 5.1 及以下的版本（11-05）

## 数据口径与披露

- **对象**：10 家企业的 GitHub 组织
  - 国内 9 家：宇树、智元、LimX、星动纪元、云深处、星海图、乐聚、傅利叶、松延动力；国外 1 家：ANYbotics
  - LimX = limxdynamics + FluxVLA，不含提 PR 用的上游 fork
  - 乐聚自本月起纳入
- **周期**：2026 年 11 月（北京时间）
  - star：10-31 18:14 与 11-30 22:59 两次快照之差（快照为当天采集完成时的状态）
  - fork / issue / PR / 版本：按每条记录的创建时间，覆盖完整的 11 月
- **指标定义**
  - 新 fork：当月新建的 fork 数，不是 fork 总数的净变化（后者会扣掉被删除的 fork）
  - 新公开仓库：10-31 快照中没有、11-30 快照中出现的仓库，不含上游 fork
- **本月起的口径修正**
  - 仓库改名按同一仓库计（按 GitHub 仓库编号匹配）
  - 归档的仓库照常计入。ANYbotics 11-17 归档的 74 个仓库（合计约 2,300 star）当时未被采集，另有 1 个在 11 月初消失，这 75 个都按最后一次采到的数值计，对月度净增影响很小
- **局限**：star、fork 不等于实际使用量；issue / PR 未区分内外部
- **披露**：本报告由 LimX 撰写，跨企业比较只用各家都能获得的公开数据。观点仅代表作者，欢迎通过 issue 指正
