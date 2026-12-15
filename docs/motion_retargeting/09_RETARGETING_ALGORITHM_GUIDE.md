# Retargeting algorithm

Parse and reconstruct source frames. Build local segment directions, fit bounded joint angles, reconstruct optional base height and travel, then combine upper/lower timelines. The batch applies finite/shape/model-limit validation, exports a sample timeline, and optionally resamples uniformly while keeping endpoints. It preserves diagnostics for invalid and unsupported files. Contact-aware filtering, optimization under dynamics and learned policies are separate future layers.
