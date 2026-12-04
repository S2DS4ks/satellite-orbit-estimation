"""Fit a planar circular orbit to noiseless, synthetic range and bearing."""
import numpy as np

MU = 398600.4418  # km^3/s^2


def model(parameters, time, station):
    radius, phase = parameters
    angle = phase + time * np.sqrt(MU / radius**3)
    relative = radius * np.column_stack((np.cos(angle), np.sin(angle))) - station
    return np.column_stack((np.linalg.norm(relative, axis=1),
                            np.arctan2(relative[:, 1], relative[:, 0])))


def residual(parameters, time, station, observed):
    delta = model(parameters, time, station) - observed
    delta[:, 1] = np.arctan2(np.sin(delta[:, 1]), np.cos(delta[:, 1]))
    return (delta / np.array([1.0, 0.001])).ravel()


def main():
    time = np.linspace(0, 1200, 25)
    station = np.array([6378.0, 0.0])
    truth = np.array([7000.0, 0.3])
    observed = model(truth, time, station)
    estimate = np.array([7020.0, 0.29])
    for _ in range(8):
        error = residual(estimate, time, station, observed)
        columns = []
        for step in (np.array([0.01, 0.0]), np.array([0.0, 1e-6])):
            before = residual(estimate - step, time, station, observed)
            after = residual(estimate + step, time, station, observed)
            columns.append((after - before) / (2 * np.linalg.norm(step)))
        derivative = np.column_stack(columns)
        correction, _, rank, _ = np.linalg.lstsq(derivative, -error, rcond=None)
        assert rank == 2, "The two parameters must be observable in this example."
        estimate += correction
    assert np.allclose(estimate, truth, rtol=0, atol=1e-8)
    print(f"synthetic_radius_km={estimate[0]:.6f} synthetic_phase_rad={estimate[1]:.6f}")


if __name__ == "__main__":
    main()

