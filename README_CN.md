# 卫星轨道最小二乘与递推估计

[English](README.md)

利用模拟测距和测角观测估计二维圆轨道半径及初相。

**技术栈** · MATLAB, numerical estimation, covariance analysis

## 系统架构

```mermaid
flowchart LR
    A["Circular orbit and station geometry"]
    B["Simulated range and bearing"]
    C["Batch and sequential estimates"]
    D["Covariance and error plots"]
    A --> B --> C --> D
```

## 观测几何与加权

用测距和测角拟合二维圆轨道半径与初相。角度残差应处理周期边界。加权用于处理两种观测量的单位差异。信息矩阵的条件数同时受几何和参数尺度影响。

$$
\rho_i=\lVert p-s_i\rVert_2,\quad \beta_i=\operatorname{atan2}(p_y-s_{iy},p_x-s_{ix}),\quad \min_\theta \lVert W^{1/2}(z-h(\theta))\rVert_2^2
$$

## 历史结果与验证边界

存档复算在 MATLAB R2024a 处理 471 条模拟观测并输出协方差和条件数曲线。结论限于仿真场景。

![历史离线脚本复算 · information-matrix-conditioning](figures/information-matrix-conditioning.png)

![历史离线脚本复算 · simulated-orbit-estimation](figures/simulated-orbit-estimation.png)

## 运行方式

**公开参考实现（本轮整理）**

运行 `python -m pip install -r requirements.txt`，再执行 `python examples/orbit_reference.py`。NumPy 参考程序从无噪声输入恢复 7000 km 和 0.3 rad，仅演示批量估计。

公开参考使用通用参数或合成输入，历史结果来自各自原工程。

## 证据与来源

来源：独立轨道仿真脚本、其他递推估计脚本和存档模拟曲线。
