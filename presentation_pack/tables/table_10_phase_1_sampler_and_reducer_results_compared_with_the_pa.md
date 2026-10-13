**Table 10. Phase 1 sampler and reducer results compared with the paper.**

| Configuration | Paper accuracy / precision / recall / F1 | Ours accuracy / precision / recall / F1 | Verdict |
|---|---|---|---|
| ROS, no reduction | 97% / about 99% / about 67-70% / about 80% | 95.44% / 74.72% / 70.06% / 72.31% | Not reproduced; split and preprocessing differ |
| ROS + RFE | 97% / about 99% / about 67-70% / about 80% | 95.44% / 74.72% / 70.06% / 72.31% | Same as baseline because RFE retained all 8 features |
| SMOTE + RFE | 97% / about 99% / about 77% / about 80% | 96.77% / 91.49% / 68.29% / 78.21% | Partially reproduced; recall differs |
| ADASYN + RFE | 97% / about 99% / about 67% / about 81% | 96.73% / 91.05% / 68.24% / 78.01% | Partially reproduced; accuracy/F1 near, precision/recall split differs |
| ROS + LDA | 97% / about 99% / about 67-70% / about 80% | 90.16% / 43.83% / 56.00% / 49.17% | Not reproduced; one-component LDA loses useful signal in this setup |

Source: `docs/final_report.md`; underlying sources named in report.
