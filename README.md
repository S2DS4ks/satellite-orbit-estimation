# Satellite Orbit Least Squares and Recursive Estimation

[简体中文](README_CN.md)

Estimate radius and initial phase in a planar circular orbit from simulated range and bearing.

**Technical stack** · MATLAB, numerical estimation, covariance analysis

## System architecture

```mermaid
flowchart LR
    A["Circular orbit and station geometry"]
    B["Simulated range and bearing"]
    C["Batch and sequential estimates"]
    D["Covariance and error plots"]
    A --> B --> C --> D
```

## Observation geometry and weighting

Range and bearing constrain a planar circular orbit with radius and initial phase as parameters. Bearing residuals should wrap at the angular seam. Weighting handles the different units. Information-matrix conditioning depends on both geometry and the scaling of the parameters.

$$
\rho_i=\lVert p-s_i\rVert_2,\quad \beta_i=\operatorname{atan2}(p_y-s_{iy},p_x-s_{ix}),\quad \min_\theta \lVert W^{1/2}(z-h(\theta))\rVert_2^2
$$

## Existing results and validation boundary

MATLAB R2024a processed 471 simulated observations in the archived replay and produced covariance and conditioning plots. The simulation does not establish real satellite tracking accuracy.

![Archived numerical replay · information-matrix-conditioning](figures/information-matrix-conditioning.png)

![Archived numerical replay · simulated-orbit-estimation](figures/simulated-orbit-estimation.png)

## How to run

**Public reference implementation (this release)**

Install `python -m pip install -r requirements.txt` and run `python examples/orbit_reference.py`. The NumPy reference recovers the noiseless example at 7000 km and 0.3 rad. It uses batch fitting only.

The reference uses generic parameters or synthetic inputs. The archived results were generated from their respective historical projects.

## Evidence and provenance

Sources: the standalone orbit study, alternative recursive MATLAB scripts and archived simulation plots.
