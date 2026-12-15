# Motion catalog and provenance

Catalog labels come from the optional cmu-mocap-index-text.txt at the selected dataset root. A clip can belong to multiple keyword-based categories, or Other. The batch manifest keeps path, file stem subject when recognizable, categories, sample count, timing and terminal state. Labels are heuristics. Distinguish trial list, discovered local files, parse successes and supported skeletons. A Windows file list alone does not supply playable BVH data.

## Local accessibility

The historical list at `/mnt/d/Booster_T2_dance_CMU_filelist.txt` contains **2,548 BVH path entries**. Its recorded dataset root, `/mnt/d/Booster_T2_dance_CMU/motion_development/motions/cmu_original`, is not present in this WSL session. No playable CMU files were found in the repository or the checked candidate directories. These historical entries are not a verified inventory of available files. The offline batch therefore had **0 actual CMU trials processed**. A synthetic fixture and an invalid file were used for verification.

When the extracted dataset is mounted, the batch manifest records actual detected paths and statuses rather than assuming the count from the list. Keep the bundle's timing and calibrated subject conventions alongside its description index.
