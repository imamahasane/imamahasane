<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/banner-dark.svg">
  <img src="images/banner-light.svg" width="100%" alt="Md Imam Ahasan. Physics-grounded generative models for medical imaging, and evaluation that separates real progress from shortcuts. Seeking PhD positions for Fall 2027. M.Sc. 2026, Chongqing University.">
</picture>

<p align="center">
  <a href="https://imamahasane.github.io/"><b>Homepage</b></a> &nbsp;·&nbsp;
  <a href="https://scholar.google.com/citations?user=BnrvbhMAAAAJ&hl=en"><b>Google Scholar</b></a> &nbsp;·&nbsp;
  <a href="https://imamahasane.github.io/cv/Md_Imam_Ahasan_CV.pdf"><b>CV</b></a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/imamahasane"><b>LinkedIn</b></a> &nbsp;·&nbsp;
  <a href="mailto:emamahasane@gmail.com"><b>emamahasane@gmail.com</b></a>
</p>

> **I am looking for a PhD position starting in Fall 2027** in medical imaging, computer vision, or trustworthy AI. My [CV](https://imamahasane.github.io/cv/Md_Imam_Ahasan_CV.pdf) has the details, and I would be glad to hear from you at [emamahasane@gmail.com](mailto:emamahasane@gmail.com).

## About

I work on machine learning for medical imaging. Two questions drive my research: how to build generative models that respect the physics of how an image is acquired, and how to tell whether a reported gain will hold up outside the benchmark it was measured on.

I completed my **M.Sc. in Computer Science at Chongqing University** in June 2026, advised by Dr. Guangchao Yang. My thesis was on low-dose CT reconstruction. I built **DACD**, a Poisson-thinning cold diffusion model with physics consistency that improves PSNR by **+1.20 dB** over the state of the art with **3.3× faster inference** (IJCNN 2026). Its follow-up, **GenDiff**, adds dose and anatomy encoding with structural prior refinement to generalize zero-shot to unseen dose levels and anatomical domains (under review at ICASSP 2027).

During a research internship at the **LIMA Center, Shenzhen Loop Area Institute** (with Dr. Zhengjun Yue), I built [**sabench**](https://github.com/imamahasane/sabench), an open toolkit for search-aware evaluation of speech-based dementia detection. Our audit of four public benchmarks found that many reported scores come from test-set search, speaker overlap, and age or recording shortcuts.

In my PhD I want to bring these threads together: generative models for medical imaging that are grounded in physics, and evaluation methods that show when their results will transfer. I am also interested in applying the same scrutiny to foundation models, where leakage and shortcuts are harder to see.

## Research interests

- **Physics-grounded generative models:** diffusion and GAN-based reconstruction for low-dose CT that stays consistent with the measured data
- **Generalization under acquisition shift:** models that hold up at unseen dose levels and on unseen anatomy
- **Trustworthy evaluation:** benchmark leakage, shortcut learning, and search-aware statistical testing for medical AI
- **Medical image analysis:** segmentation and classification of retinal, breast, and skin images

## Publications

<sub>\* corresponding author &nbsp;·&nbsp; full list on <a href="https://scholar.google.com/citations?user=BnrvbhMAAAAJ&hl=en">Google Scholar</a></sub>

### First author

**Dose-Aware Cold Diffusion with Physics Consistency for Generalizable Low-Dose CT Reconstruction**<br>
**Md Imam Ahasan**, Guangchao Yang\*, A F M Abdun Noor, S M Hasan Mahmud<br>
<kbd>IJCNN 2026</kbd> &nbsp;[Paper](https://www.researchgate.net/publication/403606252_Dose-Aware_Cold_Diffusion_with_Physics_Consistency_for_Generalizable_Low-Dose_CT_Reconstruction) · [Code](https://github.com/imamahasane/DACD)

**Toward Real-Time LDCT Reconstruction: A Sinogram-Encoded Lightweight GAN with Measurement-Domain Noise Suppression**<br>
**Md Imam Ahasan**, A F M Abdun Noor, Kah Ong Michael Goh\*, S M Hasan Mahmud\*<br>
<kbd>Computers, Materials &amp; Continua</kbd>

**Dose and Anatomy-Aware Diffusion for Low-Dose CT Reconstruction**<br>
**Md Imam Ahasan**, Chengliang Wang\*, A F M Abdun Noor, Guangchao Yang<br>
<kbd>Under review · ICASSP 2027</kbd> &nbsp;[Preprint](https://arxiv.org/abs/2607.11941) · [Code](https://github.com/imamahasane/GenDiff)

**How Much Dementia Detection Performance Survives Search-Aware Evaluation? An Audit of Speech Benchmarks**<br>
**Md Imam Ahasan**, Zhengjun Yue\*, A F M Abdun Noor<br>
<kbd>In preparation</kbd> &nbsp;[Code](https://github.com/imamahasane/sabench)

### Co-authored

**GeGLUNet: Structural Retinal Vessel Segmentation via Attention-Gated GeGLU and Contrastive Supervision**<br>
A F M Abdun Noor, **Md Imam Ahasan**, Mohammad Azam Khan, Guangchao Yang\*<br>
<kbd>PRCV 2025</kbd> &nbsp;[Paper](https://doi.org/10.1007/978-981-95-5631-1_35) · [Code](https://github.com/imamahasane/GeGLUNet)

**BiLoG-Net: A Bi-Context Location-Guided Network for Breast Mass Segmentation and Malignancy Classification in Mammography**<br>
A F M Abdun Noor, **Md Imam Ahasan**, Kah Ong Michael Goh\*, S M Hasan Mahmud<br>
<kbd>Computer Modeling in Engineering &amp; Sciences</kbd> &nbsp;[Paper](https://arxiv.org/abs/2607.10188) · [Code](https://github.com/imamahasane/BiLoG-Net)

**MoSSGate: Memory-Modulated State-Space Gating for Skin Lesion Segmentation**<br>
Anum Malik, Mahnoor Buriro, Muhammad Younas Khan, **Md Imam Ahasan**<br>
<kbd>ICCNC 2026</kbd> &nbsp;[Paper](https://www.researchgate.net/publication/408872180_MoSSGate_Memory-Modulated_State-Space_Gating_for_Skin_Lesion_Segmentation) · [Code](https://github.com/imamahasane/MoSSGate)

**TSCA-Net: Temporal-Spatial Clique Attention for Interpretable Multimodal Pedestrian Trajectory Prediction**<br>
Md Mustafizur Rahman, Guangchao Yang\*, A F M Abdun Noor, **Md Imam Ahasan**<br>
<kbd>MSN 2026</kbd> &nbsp;[Paper](https://arxiv.org/abs/2607.11939) · [Code](https://github.com/imamahasane/TSCA-Net)

**MTF-Net: Multi-Modal Temporal Feature Fusion Network for Pedestrian Intention Prediction**<br>
Md Mahfuzur Rahman, Pengzhan Zhou\*, A F M Abdun Noor, **Md Imam Ahasan**<br>
<kbd>ICCNC 2026</kbd> &nbsp;[Paper](https://www.researchgate.net/publication/408868174_MTF-Net_Multi-Modal_Temporal_Feature_Fusion_Network_for_Pedestrian_Intention_Prediction)

**Direction-Curvature Aware Feature Integration for Robust Lane Detection**<br>
Ahtisham Waheed, Yunfei Yin\*, A F M Abdun Noor, **Md Imam Ahasan**<br>
<kbd>Computers, Materials &amp; Continua</kbd> &nbsp;[Paper](https://doi.org/10.32604/cmc.2026.083456) · [Code](https://github.com/imamahasane/DCANet)

**DeltaPath: Gated Delta-Rule Encoding for Efficient Vehicle Trajectory Representation Learning**<br>
Md Ariful Islam, Ruiyuan Li\*, A F M Abdun Noor, **Md Imam Ahasan**<br>
<kbd>Under review · ICASSP 2027</kbd>

## Research experience

**Research Intern**, LIMA Center, Shenzhen Loop Area Institute (SLAI), Shenzhen &nbsp;<sub>Oct 2026 – Nov 2026</sub><br>
Advisor: Dr. Zhengjun Yue. Built sabench and audited four speech-based dementia detection benchmarks.

**Graduate Research Assistant**, Computer Vision Lab, Chongqing University &nbsp;<sub>Sep 2024 – May 2026</sub><br>
Advisor: Dr. Guangchao Yang. Designed DACD and GenDiff for low-dose CT reconstruction.

**Lab Assistant**, Data Science Lab, Daffodil International University &nbsp;<sub>Jun 2020 – Jul 2021</sub><br>
Advisor: Dr. Md Zahid Hasan. Built and evaluated machine learning models, including breast cancer classification.

## Education

**M.Sc. in Computer Science and Technology**, Chongqing University, China &nbsp;<sub>2023 – 2026</sub><br>
Fully funded by the CQU President's Scholarship. Thesis: *Research on Low-Dose Computed Tomography Image Reconstruction*.

**B.Sc. in Computer Science and Engineering**, Daffodil International University, Bangladesh &nbsp;<sub>2017 – 2021</sub><br>
Thesis: *Gronthon*, an end-to-end OCR pipeline for Bengali script.

## Selected code

| Repository | What it does |
| :-- | :-- |
| [**sabench**](https://github.com/imamahasane/sabench) | Search-aware evaluation of dementia-speech benchmarks. Re-runs the whole model search under shuffled labels to test whether a score beats what the search alone can produce from noise. |
| [**DACD**](https://github.com/imamahasane/DACD) | Physics-guided cold diffusion with an FBP warm start for low-dose CT reconstruction. |
| [**GenDiff**](https://github.com/imamahasane/GenDiff) | Dose- and anatomy-aware diffusion with structural prior refinement for low-dose CT. |
| [**dip-evolution**](https://github.com/imamahasane/dip-evolution) | Sixty years of image processing in code: classical filters, BM3D, DnCNN, SwinIR, Zero-DCE, Real-ESRGAN and SAM compared on denoising, low-light enhancement and segmentation. |

## Service and honors

- **Reviewer:** PRCV 2025, PRCV 2026, IJCNN 2026, NeurIPS 2026 Workshop WMHS, ICASSP 2027
- **Outstanding International Graduate**, Chongqing University, 2026
- **President's Scholarship** (full funding), Chongqing University, 2023 – 2026
- **Co-founder**, Shopner Khoje Foundation, a charity, 2017 – present

## Toolkit

Python · PyTorch · MONAI · scikit-learn · openSMILE · WavLM · Whisper · pyannote · Git · Linux · LaTeX · Weights & Biases
