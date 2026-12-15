# SLAM

Use the vendor-confirmed original RGB, aligned depth and calibration inputs. Match timestamps, encodings and sensor-time optical TF. Choose external TF, verified Odometry message or RGB-D VO, exactly one pose source. Keep /rtabmap/map, cloud and map TF when those are consumed.

## Individual requirements

- [SLAM-ADD-001 Use upstream mapping and synchronization](requirements/SLAM-ADD-001_USE_UPSTREAM_MAPPING_AND_SYNCHRONIZATION.md) (PROVIDED BY EXTERNAL PACKAGE)
- [SLAM-ADD-002 Verify aligned depth and CameraInfo](requirements/SLAM-ADD-002_VERIFY_ALIGNED_DEPTH_AND_CAMERAINFO.md) (REQUIRES HARDWARE VERIFICATION)
- [SLAM-ADD-003 Select a verified odometry profile](requirements/SLAM-ADD-003_SELECT_A_VERIFIED_ODOMETRY_PROFILE.md) (CONDITIONALLY REQUIRED)
- [SLAM-ADD-004 Surface mapper failure and map freshness](requirements/SLAM-ADD-004_SURFACE_MAPPER_FAILURE_AND_MAP_FRESHNESS.md) (RECOMMENDED)
