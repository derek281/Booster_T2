"""Measure and separate visible fastener instances in an RGB-D frame."""

import cv2
import numpy as np


def measure(mask, depth, intrinsics, depth_tolerance_m):
    """Project visible mask dimensions into millimeters and select a surface point."""
    rows, columns = np.nonzero(mask)
    depths = depth[rows, columns]
    valid = np.isfinite(depths) & (depths > 0.0)
    if np.count_nonzero(valid) < max(12, len(depths) * 0.60):
        return None, None

    distance = float(np.median(depths[valid]))
    valid &= np.abs(depths - distance) <= depth_tolerance_m
    if np.count_nonzero(valid) < max(12, len(depths) * 0.60):
        return None, None

    fx, fy, cx, cy = intrinsics
    points = np.column_stack((
        (columns - cx) * distance / fx,
        (rows - cy) * distance / fy,
    )).astype(np.float32)
    _, sides, _ = cv2.minAreaRect(points)
    width, length = sorted(sides)
    if width <= 0.0:
        return None, None

    surface = np.zeros_like(mask, dtype=np.uint8)
    surface[rows[valid], columns[valid]] = 1
    clearance = cv2.distanceTransform(surface, cv2.DIST_L2, cv2.DIST_MASK_PRECISE)
    _, radius, _, (u, v) = cv2.minMaxLoc(clearance)
    size = {'visible_length_mm': length * 1000.0, 'visible_width_mm': width * 1000.0}
    target = None
    if radius >= 2.0:
        z = float(depth[v, u])
        target = {
            'pixel_uv': [u, v],
            'xyz_m': [(u - cx) * z / fx, (v - cy) * z / fy, z],
        }
    return size, target


def separate(instances, depth, intrinsics, margin_px, depth_tolerance_m):
    """Return per-instance geometry, an ID image, and the closest clear candidate."""
    labels = np.zeros(depth.shape, dtype=np.uint16)
    counts = np.zeros(depth.shape, dtype=np.uint16)
    for _, _, mask in instances:
        counts += mask
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * margin_px + 1,) * 2)
    results = []
    for instance_id, (kind, score, mask) in enumerate(instances, start=1):
        labels[mask & (counts == 1)] = instance_id
        size, target = measure(mask, depth, intrinsics, depth_tolerance_m)
        rows, columns = np.nonzero(mask)
        height, width = depth.shape
        near_border = (
            columns.min() <= margin_px or rows.min() <= margin_px
            or columns.max() >= width - 1 - margin_px
            or rows.max() >= height - 1 - margin_px
        )
        nearby = cv2.dilate(mask.astype(np.uint8), kernel).astype(bool)
        near_other = np.any(nearby & (counts > mask))
        if near_border:
            blocked_by = 'image_boundary'
        elif near_other:
            blocked_by = 'adjacent_or_overlapping_instance'
        elif target is None:
            blocked_by = 'insufficient_surface_depth'
        else:
            blocked_by = None
        results.append({
            'id': instance_id,
            'class': kind,
            'confidence': score,
            'bbox_xyxy': [
                int(columns.min()), int(rows.min()), int(columns.max()) + 1, int(rows.max()) + 1,
            ],
            'size': size,
            'surface_point': target,
            'blocked_by': blocked_by,
        })

    clear = [part for part in results if part['blocked_by'] is None]
    candidate = min(clear, key=lambda part: part['surface_point']['xyz_m'][2], default=None)
    return results, labels, candidate['id'] if candidate else None
