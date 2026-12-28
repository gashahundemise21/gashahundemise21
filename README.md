<p>
  <a href="https://gashahundemise.vercel.app/">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="assets/intro-poster.jpg">
      <img src="assets/intro.webp" width="100%" alt="A 27-second silent 3D film built from 2,880 moving pixels. They spell Gashahun Demise, AI engineer, computer vision researcher and software developer. They fly apart and form a city street that separates into labelled layers, titled See it. The Real-Time Multi-Object Tracker follows people and vehicles on a busy street, and the Edge Anomaly Vision Inspector marks defects on four products. The pixels rebuild as an evaluation matrix, titled Prove it. Then comes Ship it, with Hope Lounge, a QR ordering app for a café in three languages, on a computer and a phone. The pixels spell the name again.">
    </picture>
  </a>
</p>

<p>
  <a href="https://gashahundemise.vercel.app/"><img src="assets/btn-portfolio.svg" height="40" alt="Portfolio"></a>&nbsp;
  <a href="https://www.linkedin.com/in/gashahun-demise/"><img src="assets/btn-linkedin.svg" height="40" alt="LinkedIn"></a>&nbsp;
  <a href="mailto:gashahundemise21@gmail.com"><img src="assets/btn-email.svg" height="40" alt="Email"></a>&nbsp;
  <a href="mailto:gashahundemise21@gmail.com?subject=R%C3%A9sum%C3%A9%20request"><img src="assets/btn-resume.svg" height="40" alt="Résumé on request"></a>
</p>

I build AI systems from first pixel to finished product: models that see, evaluations that prove they work, and the software that puts them in people's hands.

I'm a computer vision researcher at the [Ethiopian Artificial Intelligence Institute](https://aii.et/), and I design coding RL environments and graders for frontier-model training on contract at **Tensium**.

**Open to computer vision, AI evaluation and machine learning engineering roles.** Based in Addis Ababa (UTC+3), working remotely.

## What I do

- **See it.** Computer vision and deep learning: classification, detection and segmentation, from labeling guidelines and clean datasets to models small enough for a phone.
- **Prove it.** AI evaluation: RL environments, deterministic graders, benchmarks and rubrics, with negative controls that catch reward hacking and data leakage.
- **Ship it.** Full-stack engineering: React and TypeScript front ends, Django and FastAPI services, PostgreSQL, Docker and CI/CD.

## Selected work

### Real-Time Multi-Object Tracker

<a href="https://github.com/gashahundemise21/RealTime-MultiObject-Tracker-YOLOv11"><img src="https://raw.githubusercontent.com/gashahundemise21/RealTime-MultiObject-Tracker-YOLOv11/HEAD/docs/demo.gif" width="100%" alt="Street scene from above: each pedestrian has a numbered box and a trail, with a counting line and a shaded zone"></a>

Follows people and vehicles through video and counts line crossings and time in a zone. YOLO11 detects; I wrote the tracker itself from scratch.

- **53 FPS** on 1080p video, on an M1 laptop with the smallest detector
- **Level with BoT-SORT** on MOT17 with the same detections: 50.1 against 50.3 HOTA

Python, YOLO11, OpenCV, NumPy, SciPy · [Source](https://github.com/gashahundemise21/RealTime-MultiObject-Tracker-YOLOv11) · [Case study](https://gashahundemise.vercel.app/projects/mot-tracker) · Clip adapted from [MOT17](https://motchallenge.net/), CC BY-NC-SA 3.0

### Edge Anomaly Vision Inspector

<a href="https://github.com/gashahundemise21/Edge-Anomaly-Vision-Inspector"><img src="https://raw.githubusercontent.com/gashahundemise21/Edge-Anomaly-Vision-Inspector/HEAD/docs/examples.png" width="100%" alt="Seven products in three rows: the photo, the true defect, and the model's heatmap marking the defect"></a>

Finds manufacturing defects and shows where they are, after training only on photos of good parts.

- **0.977 image AUROC**, averaged over the 15 MVTec AD categories
- **Under 9 MB** per model, as one ONNX file that runs without PyTorch

Python, PyTorch, ONNX Runtime, OpenCV · [Source](https://github.com/gashahundemise21/Edge-Anomaly-Vision-Inspector) · [Case study](https://gashahundemise.vercel.app/projects/edge-anomaly-inspector) · Photos adapted from [MVTec AD](https://www.mvtec.com/company/research/datasets/mvtec-ad), CC BY-NC-SA 4.0

### Hope Lounge

<a href="https://github.com/gashahundemise21/hope-lounge"><img src="assets/hope-lounge-menu.jpg" width="100%" alt="Hope Lounge customer page: the café menu with categories, prices, add-to-cart buttons and a switch between English, Afaan Oromoo and Amharic"></a>

Guests at a café scan a table QR code, order in English, Amharic or Afaan Oromoo, and follow the order until it is served. Staff run the kitchen queue, menu and tables from one dashboard. I led the project and built the frontend, working with Gosaye Woyo.

React, Django REST Framework, PostgreSQL, Docker · [Live demo](https://hope-lounge.vercel.app) · [Source](https://github.com/gashahundemise21/hope-lounge) · [Case study](https://gashahundemise.vercel.app/projects/hope-lounge)

### More projects

| Project | What it does | Built with |
| :-- | :-- | :-- |
| [**SaaSForge**](https://github.com/gashahundemise21/saasforge) | Multi-tenant SaaS reference build, with tests that check one organization can't reach another's data | FastAPI, PostgreSQL, Redis, Next.js |
| [**Internship management system**](https://gashahundemise.vercel.app/projects/internship-hub) | One placement record shared by students, advisors, supervisors and companies | Django, Channels, React |
| [**Evaluation dashboard**](https://gashahundemise.vercel.app/projects/evaluation-dashboard) | Runs model evaluations and charts their performance (source not public) | React, FastAPI, PyTest |
| [**Data validation toolkit**](https://gashahundemise.vercel.app/projects/data-validation-toolkit) | Flags inconsistencies in large datasets and benchmarks configurations (source not public) | Python, Pandas, NumPy |
| [**TaskFlow**](https://github.com/gashahundemise21/task-board-app) | Typed Kanban board with search, status changes and component tests | React, TypeScript, Vite |
| [**Password generator**](https://github.com/gashahundemise21/secure-password-generator-app) | Strong passwords made in the browser with the Web Crypto API, never sent anywhere | React, Vite, Vitest |
| [**Portfolio**](https://github.com/gashahundemise21/gashahun-demise-portfolio) | Source of my website, with content and accessibility tests | Next.js, TypeScript |

## Experience

| Role | Where | When |
| :-- | :-- | :-- |
| AI/ML Engineer, RL environments | Tensium, contract | 2026 – present |
| Computer Vision Researcher | Ethiopian Artificial Intelligence Institute | Jul 2025 – present |
| AI Research & Evaluation Specialist | AfterQuery, contract | 2026 |
| Data Communication & Security Intern | AASTU ICT and Research Center | 2024 – 2025 |

<details>
<summary><b>What I did in each role</b></summary>

**Tensium**
- Design long-horizon coding environments for training and evaluating frontier AI models.
- Write ML engineering tasks on pipeline debugging, data leakage, evaluation failures and performance.
- Build deterministic graders and containerized runs in Python and Docker, with reference solutions and negative controls against reward hacking.

**Ethiopian Artificial Intelligence Institute**
- Develop computer vision for agriculture, from image classification to monitoring and growth assessment.
- Run annotation pipelines: class taxonomies, labeling guidelines, edge-case rules and QA.
- Curate and validate image datasets, and convert annotations across YOLO, COCO and Pascal VOC.

**AfterQuery**
- Designed benchmarks that test AI agents on retrieval, multimodal reasoning, web research and evidence synthesis.
- Wrote engineering tasks with evidence-grounded reference solutions and strict rubrics.
- Ran adversarial evaluations on frontier-model rollouts and reconciled human grading with automated judges.

**AASTU ICT and Research Center**
- Supported university-wide network and security operations, and documented operating and security procedures.

</details>

## Tools

**Languages**

<p>
  <img src="assets/icons/python.svg" width="48" height="48" alt="Python" title="Python">
  <img src="assets/icons/typescript.svg" width="48" height="48" alt="TypeScript" title="TypeScript">
  <img src="assets/icons/javascript.svg" width="48" height="48" alt="JavaScript" title="JavaScript">
  <img src="assets/icons/c.svg" width="48" height="48" alt="C" title="C">
  <img src="assets/icons/cplusplus.svg" width="48" height="48" alt="C++" title="C++">
</p>

**Vision and ML**

<p>
  <img src="assets/icons/tensorflow.svg" width="48" height="48" alt="TensorFlow" title="TensorFlow">
  <img src="assets/icons/pytorch.svg" width="48" height="48" alt="PyTorch" title="PyTorch">
  <img src="assets/icons/keras.svg" width="48" height="48" alt="Keras" title="Keras">
  <img src="assets/icons/opencv.svg" width="48" height="48" alt="OpenCV" title="OpenCV">
  <img src="assets/icons/scikitlearn.svg" width="48" height="48" alt="scikit-learn" title="scikit-learn">
  <img src="assets/icons/numpy.svg" width="48" height="48" alt="NumPy" title="NumPy">
  <img src="assets/icons/pandas.svg" width="48" height="48" alt="Pandas" title="Pandas">
</p>

**Web**

<p>
  <img src="assets/icons/react.svg" width="48" height="48" alt="React" title="React">
  <img src="assets/icons/nextjs.svg" width="48" height="48" alt="Next.js" title="Next.js">
  <img src="assets/icons/tailwindcss.svg" width="48" height="48" alt="Tailwind CSS" title="Tailwind CSS">
  <img src="assets/icons/django.svg" width="48" height="48" alt="Django" title="Django">
  <img src="assets/icons/fastapi.svg" width="48" height="48" alt="FastAPI" title="FastAPI">
  <img src="assets/icons/nodejs.svg" width="48" height="48" alt="Node.js" title="Node.js">
  <img src="assets/icons/express.svg" width="48" height="48" alt="Express.js" title="Express.js">
</p>

**Data and delivery**

<p>
  <img src="assets/icons/postgresql.svg" width="48" height="48" alt="PostgreSQL" title="PostgreSQL">
  <img src="assets/icons/mysql.svg" width="48" height="48" alt="MySQL" title="MySQL">
  <img src="assets/icons/docker.svg" width="48" height="48" alt="Docker" title="Docker">
  <img src="assets/icons/linux.svg" width="48" height="48" alt="Linux" title="Linux">
  <img src="assets/icons/githubactions.svg" width="48" height="48" alt="GitHub Actions" title="GitHub Actions">
  <img src="assets/icons/pytest.svg" width="48" height="48" alt="PyTest" title="PyTest">
  <img src="assets/icons/jest.svg" width="48" height="48" alt="Jest" title="Jest">
</p>

**Evaluation:** RL environments, deterministic graders, rubrics, adversarial testing, leakage checks

**Also:** SQL, YOLO, ONNX Runtime, TensorFlow Lite, Grad-CAM

## Education

- **B.Sc. in Electrical and Computer Engineering**, Addis Ababa Science and Technology University, 2021 – 2025
- **Deep Learning for Computer Vision**, WorldQuant University, Feb 2025
- **Full-Stack Development**, WabiSkills (Yomtech Global), Sep 2026

I speak Amharic and Afaan Oromoo natively, and English at a professional level.

## Contact

I'm glad to talk about computer vision research, AI evaluation and machine learning engineering roles. Email is best: **[gashahundemise21@gmail.com](mailto:gashahundemise21@gmail.com)**. You can also find me on [LinkedIn](https://www.linkedin.com/in/gashahun-demise/) and [ORCID](https://orcid.org/0009-0003-5608-6712).
