# Recipe: Brain Sciences 2025, 15:1188, supplementary Table S2

**Plain recipe:** After NumPy's legacy random generator is started with `seed(42)`, its first 23 numbers, stretched to run from 87 to 94, are the 23 "Mean Efficiency (%)" values of Table S2 in printed order. The next 23 numbers, stretched to run from 1.5 to 2.8, are the 23 "Standard Deviation" values. Each is printed to 10 significant digits.

**Generator and seed:** NumPy legacy `RandomState` (`np.random.uniform`), seed 42.

**Stream positions:** Mean Efficiency draws 0–22; Standard Deviation draws 23–45 (screen: rows 15–22 = draws 37–44; extension: rows 3–14 = draws 25–36).

**Independent values counted:** 44 (scorer: 6 fitted constants, excess 387.89 bits, less than 1 in a trillion).

**Fitted constants:** 87, 94; 1.5, 2.8 (round).

**Derived values:** 44 CI limits = mean ∓ 1.959964·SD/√n.

**Not reproduced:** DCM SD (2.092809079 printed, 2.092890979 generated; its printed CI fits the generated SD); GANs CI lower (91.62543391 vs 91.62543991); Bayesian Fusion CI upper (88.422895 vs 88.4228959). Not counted though equal: SD row 1 (single cell); Sample Size, 23 of 23 equal to `randint(45, 100)` continuing the stream (integer draws untested by the extension tool); Table S3, 32 of 32 equal after re-seeding 42 (`uniform(85,95)`, `uniform(85,95)`, `uniform(50,200)`) averaged over algorithm groups that are not published and were fitted by hand. Screen of the leftover columns on other seeds: no hit.

**Authors' code and data:** none linked; Data Availability: "No new data were created or analyzed in this study." Methods: "no simulated data were used."

**Verdict:** finding (agree).
