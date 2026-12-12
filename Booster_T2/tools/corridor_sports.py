"""Recognize the three simulated ball designs using RGB and metric depth."""

import cv2
import numpy as np


def classify(colors):
    hue, saturation, value = colors.T
    saturated = saturation > 100
    if np.mean(saturated & (hue >= 4) & (hue <= 19)) > 0.55:
        return "basketball"
    if (np.mean(saturated & (hue >= 85) & (hue <= 125)) > 0.12
            and np.mean(saturated & (hue >= 19) & (hue <= 40)) > 0.12):
        return "volleyball"
    if np.median(saturation) < 45 and np.percentile(value, 90) - np.percentile(value, 10) > 42:
        return "football"
    return "sports ball"


def find_balls(gray, image, depth, intrinsics):
    """Return pixel circles and camera-frame centers of balls confirmed by depth."""
    circles = cv2.HoughCircles(
        cv2.medianBlur(gray, 5), cv2.HOUGH_GRADIENT, 1.2, 32,
        param1=80, param2=24, minRadius=10, maxRadius=75,
    )
    if circles is None:
        return []
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    height, width = depth.shape
    fx, fy, cx, cy = intrinsics
    matches = []
    for u, v, r in circles[0]:
        if not (r <= u < width - r and r <= v < height - r):
            continue
        ys, xs = np.mgrid[int(v-r):int(v+r):3, int(u-r):int(u+r):3]
        inside = (xs-u)**2 + (ys-v)**2 < (0.7*r)**2
        ys, xs = ys[inside], xs[inside]
        z = depth[ys, xs]
        valid = np.isfinite(z) & (0.12 < z) & (z < 7.0)
        if valid.sum() < max(18, 0.8 * len(z)):
            continue
        ys, xs, z = ys[valid], xs[valid], z[valid]
        points = np.column_stack(((xs-cx)*z/fx, (ys-cy)*z/fy, z))
        mean = points.mean(axis=0)
        local = points - mean
        coefficients = np.linalg.lstsq(
            np.column_stack((2*local, np.ones(len(local)))),
            np.sum(local**2, axis=1), rcond=None,
        )[0]
        center = coefficients[:3] + mean
        distances = np.linalg.norm(points - center, axis=1)
        radius = np.median(distances)
        if (not 0.08 <= radius <= 0.15
                or np.percentile(np.abs(distances-radius), 90) > 0.006
                or not 0.7 < r * center[2] / (fx * radius) < 1.45):
            continue
        matches.append((classify(hsv[ys, xs]), (u, v, r), center))
    return matches
