# 卫星轨道最小二乘与递推估计

[English](README.md)

**技术栈** · MATLAB, numerical estimation, covariance analysis

## 项目简介

利用模拟测距和测角观测估计二维圆轨道半径及初相。

## 系统架构

```mermaid
flowchart LR
    A["Circular orbit and station geometry"]
    B["Simulated range and bearing"]
    C["Batch and sequential estimates"]
    D["Covariance and error plots"]
    A --> B --> C --> D
```


## 数学模型

$$
n=\sqrt{\mu/R^3},\qquad p(t)=R[\cos(\theta_0+nt),\sin(\theta_0+nt)]^\mathsf T
$$

## 算法与实现

圆轨道传播后生成相对测站观测及雅可比矩阵，对比批量估计、递推更新与协方差。

## 实验或仿真结果

观测与噪声均为模拟。历史误差值依赖对应脚本和设置，另见本地复现记录及重绘曲线。

独立脚本生成并处理 471 条模拟观测，导出两张曲线。随机观测噪声由原有脚本生成。

![471 条模拟观测的估计和协方差](figures/simulated-orbit-estimation.png)

*471 条模拟观测的估计和协方差*

![本次模拟的信息矩阵条件数](figures/information-matrix-conditioning.png)

*本次模拟的信息矩阵条件数*

## 仓库结构

公开版本提供双语技术说明、架构图和已审查的计算曲线。下方运行说明对应历史工程环境与入口。

## 环境与用法

MATLAB。orbit_full.m 是独立仿真入口。feitong1.m 使用符号求导，需要 Symbolic Math Toolbox。

## 证据来源与署名

orbit_full.m、main1.m 和 orbit_cov_analysis.m。不同脚本使用不同单位约定。

核对课程资料、报告身份字段及代码来源。部分脚本头部记录辅助实现痕迹。

原始资产的再分发须获得相应权利人的许可。
