<p align="center">
  <img src="images/cover-2026-11-en.png" alt="Embodied AI Open-Source Watch, November 2026: attention goes to repos you can use without buying the robot" width="100%">
</p>

<p align="center">
  <a href="README.md">中文</a> | <b>English</b>
</p>

# Embodied AI Open-Source Watch · November 2026

<sub>PDF: [English](https://github.com/limxdynamics/embodied-ai-insights/releases/download/2026-11/embodied-ai-insights-2026-11-en.pdf) · [中文](https://github.com/limxdynamics/embodied-ai-insights/releases/download/2026-11/embodied-ai-insights-2026-11.pdf)</sub>

<sub>This report is written by the LimX team from a daily archive of the public GitHub API. The method and the conflict-of-interest disclosure are at the [end](#method-and-disclosure).</sub>

## The month at a glance

1. **Industry**: the 10 companies gained 1,340 stars combined, a growth rate of 3.1%
   - About 43,000 stars at the end of October; without Leju, newly tracked this month, the gain is 1,334, slightly more than October's 1,292
   - 242 new forks, 14% fewer than in October
2. **Companies**: Unitree first at +615; AgiBot second at +470 (on genie_sim, up from third in October); LimX third at +98
3. **What grew**: repositories you can use without special hardware; AgiBot's simulation platform genie_sim alone took 28%
4. **What didn't**: the 17 newly public repositories gained 73 stars combined; the 8 that support dexterous hands and grippers gained only 3
5. **Demand**: 8 of Unitree's 23 user questions were about new robot models, mostly asking for model data such as joint parameters and CAD

## Stars by company

![Net star gain and growth rate in November](images/star-growth-by-company-2026-11-en.png)

> LimX 98 = main account 53 + FluxVLA 45. For ANYbotics, 75 repositories stopped being collected in November (74 were archived on 11-17); their last collected values are used. See the [method](#method-and-disclosure).

## Stars by category

![Stars by category](images/star-by-category-2026-11-en.png)

## Trends this month

### 1. The repositories that grew most need no special hardware

AgiBot's [genie_sim](https://github.com/AgibotTech/genie_sim) gained 376 stars in November, 28% of the 10-company total, and was still speeding up at the end of the month. It is a simulation platform open-sourced a year and a half ago, and both of its November releases built out evaluation. v3.5.0 (11-03) added four kinds of evaluation tasks (fine manipulation, dexterous hands, whole-body coordination and cross-embodiment) plus 25 sandbox scenes, and plugs straight into the four leaderboards of the RoboColiseum evaluation platform: once a policy runs locally, it can be submitted for ranking. v3.6.0 (11-16) pinned dependencies and moved to a dedicated image so that evaluation results can be reproduced. Six PRs were merged during the month, including fixes to scoring rules from outside developers.

![New stars per week for genie_sim and VPP2](images/genie-sim-vs-vpp2-2026-11-en.png)

For comparison, RobotEra's paper code VPP2 gained 347 in October, its first month, but only 47 in November, and fewer each week.

In second place, Unitree's [Qmini](https://github.com/unitreerobotics/Qmini) also needs no complete robot: it is a 3D-printed biped open-sourced in June 2025 that you can print and fit with motors yourself. It has not been updated for over a year, yet it gained 136 stars and 23 new forks in November, against +19 and +12 stars and 5 forks in total in September and October. The growth began on 11-04 with +50 in three days and then held at about 3 a day. Unitree's other repositories showed nothing unusual over the same period, and the timing matches a post shared on social media.

**Takeaway**: attention to paper code tends to be a one-off. Repositories that let people put their own approach up for comparison (genie_sim) or build something themselves (Qmini) keep attention. When outside content brings a repository attention, complete supporting material (Qmini has a bill of materials, STEP files and an assembly guide) is what keeps it.

### 2. Conversely, what didn't grow mostly needs hardware you have to buy

This compares attention, not value. Older repositories took 81% of the new stars (57% in October), and 87% for Unitree. The 17 newly public repositories gained only 73 stars combined, and the difference comes down to audience: 8 that support dexterous hands and grippers (7 from AgiBot, 1 from RobotEra) gained 3 stars combined, while the other 9 gained 70. The most went to AgiBot's paper code LIFE (25), followed by Unitree's R1-7A teleoperation, DeepRobotics' s10-piper-sdk and awesome-limx at 11 each.

![Where November's new stars came from](images/star-sources-by-repo-2026-11-en.png)

AgiBot's releases this month also centred on dexterous hands: of the 27 releases across the 10 companies in November, 25 came from AgiBot, and 22 belong to its dexterous-hand and data-glove product lines (SDKs, tools, firmware and models for OmniHand and OmniGlove).

Few stars does not mean no users. The installers attached to this product line's November releases were downloaded 117 times (87 for the data-glove tools), far more than its stars, yet it got no issues and 3 forks during the month: users download and use it but rarely engage on GitHub.

Both are about dexterous hands, yet the result is the opposite of trend 1, and the difference is who can use them. The dexterous-hand (Rubik's cube) tasks in genie_sim need no hardware and anyone can run them; the OmniHand and OmniGlove SDKs, firmware and tools are mainly for people who bought the hand.

**Takeaway**: stars reflect how many people can use something. Hardware support repositories mainly serve existing customers, so stars cannot measure their value; downloads and user questions are better measures. To widen attention, add parts that work without the hardware, such as simulation models, evaluation tasks and sample data.

### 3. People who can use the robots are waiting for data on new models

Now look at the people already using these repositories. New forks were distributed as in October: RL training most, then SDKs, ROS, teleoperation and deployment.

| Category | Most-forked repositories (new forks in November) | Total | Share |
| --- | --- | ---: | ---: |
| RL training | unitree_rl_mjlab 17, unitree_rl_lab 14, unitree_mujoco 10, unitree_rl_gym 10, rl_training 6 | 68 | 28% |
| Tools / other | Qmini 23, LeTools-Learning 4, agibot_D1_Edu-Ultra 3 | 45 | 19% |
| VLA / world models | FluxVLA 7, video-prediction-policy-2 5, FluxHermes 4, unifolm-wla 3 | 28 | 12% |
| Teleoperation / data collection | xr_teleoperate 16, unitree_lerobot 3 | 20 | 8% |
| SDK / drivers | unitree_sdk2_python 6, unitree_sdk2 3, agilink_omnihand_sdk 3 | 20 | 8% |
| ROS integration | unitree_ros2 8, unitree_ros 7 | 19 | 8% |
| Deployment / on-robot | sdk_deploy 5, agibot_x1_infer 3, Lite3_rl_deploy 3 | 11 | 5% |
| 6 other categories | simulation platforms 11 (genie_sim 9), perception / SLAM 9, robot models 6 and others | 31 | 13% |

Of Unitree's 23 user questions, 8 were about new models: 6 about R1 / R1-7A and 2 about G1-D. Of the 6 on R1, 4 asked for model data (joint limits and torques, head CAD, the command definition for the ankle joints, getting the head camera stream) and 2 asked about teleoperation support. They are the same kind of need as October's questions about adapting to H2 and R1.

**Takeaway**: when a new model ships, publish model data such as joint parameters, CAD and interface definitions alongside the simulation, training and SDK support.

### Our view this month

November's attention went to repositories that people without the robot can still use: simulation and evaluation, RL training, SDKs, and Qmini, which you can build yourself. Hardware support repositories that only serve existing customers got few stars and little discussion, even though people download and use them. Our view: at this stage, how much attention an open-source repository gets depends mainly on whether people who have not bought the robot can use it. Hardware support is still necessary, but it should be measured by downloads and user questions, not stars.

## Data for the month

### Growth chart: top 14

![Growth chart: top 14](images/top-repos-2026-11-en.png)

### Community activity (October → November)

![Community activity: October vs November](images/community-activity-2026-11-en.png)

### Response to questions

| Company | User questions in November | With comments | Closed | All-time open issues |
| --- | ---: | ---: | ---: | ---: |
| Unitree | 23 | 7 | 1 | 820 |
| AgiBot | 7 | 5 | 2 | 157 |
| LimX (incl. FluxVLA) | 3 | 2 | 0 | 16 |
| Galaxea | 3 | 0 | 0 | 34 |
| RobotEra | 2 | 0 | 1 | 34 |
| DeepRobotics | 1 | 1 | 0 | 20 |
| ANYbotics | 1 | 0 | 0 | 267 |

> Unitree's figures exclude 1 model-audit issue filed by the third-party account PHM-Audit, which is not a user question.

### Releases

- **AgiBot** (25)
  - Simulation platform: genie_sim v3.5.0 (11-03), v3.6.0 (11-16)
  - OmniHand dexterous hand (15): agilink_omnihand_sdk v1.1.11 / v1.1.12, plus updates to its tools, firmware and models
  - OmniGlove data glove (7): agilink_omniglove_sdk v1.0.0 / v1.0.1, agilink_omniglove_toolbox v0.2.8 to v1.0.3
  - Other: 1 for IsaacCapture
- **Unitree** (2)
  - Robot arm: D2-Arm v1.0.0 (11-09)
  - Simulation: a unitree_sim_isaaclab release for Isaac Sim 5.1 and earlier (11-05)

## Method and disclosure

- **What is counted**: the GitHub organisations of 10 companies
  - 9 in China: Unitree, AgiBot, LimX, RobotEra, DeepRobotics, Galaxea, Leju, Fourier, PNDbotics; 1 outside China: ANYbotics
  - LimX = limxdynamics + FluxVLA, excluding forks kept only for upstream pull requests
  - Leju is included from this month
- **Period**: November 2026 (Beijing time)
  - Stars: the difference between the snapshots of 10-31 18:14 and 11-30 22:59 (each snapshot is the state when that day's collection finished)
  - Forks, issues, PRs and releases: counted by the creation time of each record, covering all of November
- **Definitions**
  - New forks: forks created during the month, not the net change in the fork count (which subtracts deleted forks)
  - Newly public repositories: repositories in the 11-30 snapshot but not the 10-31 snapshot, excluding upstream forks
- **Method changes from this issue**
  - A renamed repository counts as the same repository (matched by GitHub repository id)
  - Archived repositories are still counted. The 74 repositories ANYbotics archived on 11-17 (about 2,300 stars combined) were not collected at the time, and 1 more disappeared in early November; all 75 use their last collected values, which has little effect on the monthly gain
- **Limits**: stars and forks do not equal actual usage; issues and PRs do not separate company staff from outside contributors
- **Disclosure**: this report is written by LimX. Cross-company comparisons use only public data that is available for every company. The views are the authors' own; corrections are welcome in an issue
