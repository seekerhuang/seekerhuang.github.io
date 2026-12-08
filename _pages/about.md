---
permalink: /
title: ""
excerpt: ""
author_profile: true
mathjax: false
redirect_from: 
  - /about/
  - /about.html
---

{% if site.google_scholar_stats_use_cdn %}
{% assign gsDataBaseUrl = "https://cdn.jsdelivr.net/gh/" | append: site.repository | append: "@" %}
{% else %}
{% assign gsDataBaseUrl = "https://raw.githubusercontent.com/" | append: site.repository | append: "/" %}
{% endif %}
{% assign url = gsDataBaseUrl | append: "google-scholar-stats/gs_data_shieldsio.json" %}

<span class='anchor' id='about-me'></span>

I am Tengjun Huang, an MPhil student in Artificial Intelligence at **The Hong Kong University of Science and Technology (Guangzhou)**, advised by [Prof. Hui Xiong](https://scholar.google.com/citations?user=cVDF1tkAAAAJ) **(IEEE, ACM, AAAI, AAAS, CAAI and CCF Fellow)**. I received my bachelor's degree in Artificial Intelligence from **Shandong University**, where I was advised by [Prof. Jianhua Yin](https://scholar.google.com/citations?user=aZZfn90AAAAJ). My passion lies in uncovering the intricate relationships between diverse perceptual modalities and behavioral paradigms. My research interests are primarily focused on multimodal learning, MLLM, and representation learning.

My previous work has centered around computer vision and multimodal learning, delving into the intrinsic connections between a single modality and multiple other modalities. I also possess a background in video understanding, medical image segmentation, and self-supervised learning. Meanwhile, I am also interested in exploring the application of LLM-based agents in multimodal learning.

In my research, I aim to go beyond the surface-level understanding of data and instead seek to uncover deeper. Currently, an increasing number of approaches focus on scaling up data and models to address the gaps between different modalities, with the aim of learning holistic semantic connections. However, it may also be important to pay attention to underlying issues that cannot be resolved by simply enlarging the task scale. On the other hand, we should perhaps explore more diverse learning paradigms, such as more fundamental task design, more efficient feature storage structures, more generalized optimization methods, and tighter representation coupling. This approach ensures that when conventional development paths encounter challenging dilemmas, we still have various alternative strategies to explore. This perspective drives me to explore innovative methods and frameworks that can effectively integrate and leverage these interactions.

I am looking for **PhD opportunities for Fall 2027**. If you are interested in discussing my research, please feel free to contact me. [[**📧Email**](mailto:tjhof321@gmail.com)]


# 🔥 News
- *2026.10*: &nbsp;📝 Submitted one paper to **VLDB 2027** (sole first author).
- *2026.05*: &nbsp;📝 Submitted one paper to **NeurIPS 2026** (co-author).
- *2025.09*: &nbsp;🎓 Started my MPhil in **Artificial Intelligence** at **HKUST(GZ)** with a **full scholarship**.
- *2025.06*: &nbsp;🎓 Graduated from **Shandong University**. Completed my bachelor thesis with **Excellent**.
- *2025.01*: &nbsp;🎉 Thrilled to receive an **offer from HKUST(GZ)** for the MPhil program.
- *2024.03*: &nbsp;🎉 My independent work on "Multimodal Representation Alignment and Efficient Transfer Learning" was accepted to ML4RS of the **Twelfth International Conference on Learning Representations (ICLR 2024)**.
- *2023.11*: &nbsp;🏆 Achieved **2nd place (Runner-up) in all tracks** of the NeurIPS 2023 Road Event Detection with Requirements Challenge and was invited to give an **oral presentation** at NeurIPS 2023. ***(Competed as a One-Person Team: Track 1 — ranked 2nd out of 318 submissions by different teams, Track 2 — ranked 2nd out of 149 submissions by different teams)***.


# 📝 Selected Papers 

<sup>&#42;</sup> Equal contribution. <sup>†</sup> Corresponding author.

<h2><b>Every Hint Is a Hypothesis: Teaching Reasoning Without Imitation</b></h2>
**Tengjun Huang**, Yijie Xu, Fuxiang Zhai, Hui Xiong<sup>†</sup><br>
*Under review.*

<div class="paper-links">
  {% include paper-badge.html kind="arxiv" url="https://arxiv.org/abs/2612.09090" label="2612.09090" %}
  {% include paper-badge.html kind="github" url="https://github.com/seekerhuang/HintFork" label="Code" stars="seekerhuang/HintFork" %}
</div>

<h2><b>Reprise: One Graph Pass for Two GNN Updates</b></h2>
**Tengjun Huang**, Haiqi Jiang, Fuxiang Zhai, Yijie Xu, Hui Xiong<sup>†</sup><br>
*Under review at VLDB 2027.*

<h2><b>Efficient Remote Sensing with Harmonized Transfer Learning and Modality Alignment</b></h2>  
**Tengjun Huang**  
*The Twelfth International Conference on Learning Representations (ICLR 2024), ML4RS.*

<div class="paper-links">
  {% include paper-badge.html kind="iclr" url="https://iclr.cc/media/iclr-2024/Slides/22002.pdf" label="Paper" %}
  {% include paper-badge.html kind="arxiv" url="https://arxiv.org/abs/2404.18253" label="2404.18253" %}
  {% include paper-badge.html kind="github" url="https://github.com/seekerhuang/HarMA" label="Code" stars="seekerhuang/HarMA" %}
  <span class="show_paper_citations" data="K09z_dEAAAAJ:d1gkVwhDpl0C"></span>
</div>

<h2><b>FoLA: Latent Forethought Guides Unified Image Generation</b></h2>
Fuxiang Zhai, Sixiang Chen, **Tengjun Huang**, Yingjin Li, Lei Zhu<sup>†</sup><br>
*Under review.*

<div class="paper-links">
  {% include paper-badge.html kind="arxiv" url="https://arxiv.org/abs/2611.36426" label="2611.36426" %}
  {% include paper-badge.html kind="github" url="https://github.com/fuxiangzhai/FoLA" label="Code" stars="fuxiangzhai/FoLA" %}
</div>

<h2><b>PlayCompass: Recursive Self-Improvement for Game Generation with Visually Grounded Evolving Rubrics</b></h2>
Fuxiang Zhai, Sixiang Chen, **Tengjun Huang**, Lei Zhu<sup>†</sup><br>
*Under review.*

<div class="paper-links">
  {% include paper-badge.html kind="arxiv" url="https://arxiv.org/abs/2611.36378" label="2611.36378" %}
  {% include paper-badge.html kind="github" url="https://github.com/fuxiangzhai/PlayCompass" label="Code" stars="fuxiangzhai/PlayCompass" %}
</div>

<h2><b>Latent Action Control for Reasoning-Guided Unified Image Generation</b></h2>  
Fuxiang Zhai<sup>&#42;</sup>, Sixiang Chen<sup>&#42;</sup>, Yingjin Li, Shuaibo Li, Jianyu Lai, **Tengjun Huang**, Lei Zhu<sup>†</sup>  
*Under review.*

<div class="paper-links">
  {% include paper-badge.html kind="arxiv" url="https://arxiv.org/abs/2605.16961" label="2605.16961" %}
  <span class="show_paper_citations" data="K09z_dEAAAAJ:9yKSN-GCB0IC"></span>
</div>



# 🎖 Honors and Awards
- **2nd Place Worldwide (Runner-up) in All Tracks (Oral Presentation &amp; Competed Solo)**, NeurIPS 2023 ROAD-R Challenge, 2023
- **National Gold Medal**, Chinese Collegiate Algorithm Design &amp; Programming Challenge Contest, 2022
- **Asian Second Prize (Leader)**, Asia and Pacific Mathematical Contest in Modeling, 2022
- **Top 0.2% Worldwide (Solo)**, Alibaba Cloud Tianchi Tmall Repurchase Prediction Challenge, 2023
- **Second Prize**, National College Mathematical Contest (CMC, organized by the Chinese Mathematical Society), 2022
- **Second Prize (Leader)**, China Contemporary Undergraduate Mathematical Contest in Modeling (CUMCM), 2022
- **First Prize (Top 5% &amp; Leader)**, Mathematical Modeling Contest of Shandong University, 2022
- **National Third Prize**, **National Finals** of New Engineering National Innovation Competition, 2023
- **National Third Prize (Top 3%)**, The 17th iCAN Innovation Contest (**National Finals**), 2023
- **First-Class (Top 1.2%)**, Research and Innovation Scholarship of Shandong University, 2022

# 💡 Patents
<h2><b>Old people's behavioral safety monitored control system</b></h2>  
Jiahui Cui, **Tengjun Huang**, Dongxu Liu, Xiaohuan Zhao, Siyuan Niu, Jiayi Lu, Yunhan Hu, Zhengshuai Jiang, Guangrun Wu  
**Invention Patent Grant**, China National Intellectual Property Administration.  
Publication of CN116246424B.  
<!-- [[**Patent**](https://patents.google.com/patent/CN116246424A/en)]   -->

# 📖 Educations
<ul class="education-list">
  <li class="education-entry">
    <span class="education-entry__logo"><img src="{{ '/assets/images/education/hkust.svg' | relative_url }}" width="34" height="52" loading="lazy" alt="" /></span>
    <div class="education-entry__content">
      <strong class="education-entry__school">The Hong Kong University of Science and Technology (Guangzhou)</strong>
      <div class="education-entry__details">MPhil Student in <strong>Artificial Intelligence</strong> (Full Scholarship) <span class="education-entry__date">2025 - (expected 2027)</span></div>
      <div class="education-entry__details">Advisor: <a href="https://scholar.google.com/citations?user=cVDF1tkAAAAJ">Prof. Hui Xiong</a>.</div>
    </div>
  </li>
  <li class="education-entry">
    <span class="education-entry__logo"><img src="{{ '/assets/images/education/sdu.svg' | relative_url }}" width="51" height="52" loading="lazy" alt="" /></span>
    <div class="education-entry__content">
      <strong class="education-entry__school">Shandong University</strong>
      <div class="education-entry__details">B.Eng. in <strong>Artificial Intelligence</strong> <span class="education-entry__date">2021 - 2025</span></div>
      <div class="education-entry__details">Advisor: <a href="https://scholar.google.com/citations?user=aZZfn90AAAAJ">Prof. Jianhua Yin</a>.</div>
    </div>
  </li>
</ul>

- *Language*: **English (IELTS 7.0, Writing 7.0)**, Chinese.

# 💼 Academic Service
- *Journal Reviewer*: **IEEE Transactions on Artificial Intelligence (TAI)**.

# 💬 Oral Presentations
- *Dec 2023*, the Thirty-seventh Annual Conference on Neural Information Processing Systems (NeurIPS 2023), Ernest N. Morial Convention Center, New Orleans, US, Room 353.
