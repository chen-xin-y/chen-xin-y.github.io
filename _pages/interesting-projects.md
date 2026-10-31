---
layout: archive
title: "Projects"
permalink: /projects/
author_profile: true
redirect_from:
  - /interesting-projects/
---

<section class="project-gallery" id="projects">
  <a class="project-gallery__card" href="#eitboard">
    <div class="project-gallery__thumb">
      <img src="/images/projects/EITDevelopment.png" alt="Rendered electrical impedance tomography hardware boards from EIT V5 through Compact V4">
    </div>
    <div class="project-gallery__body">
      <p class="project-gallery__eyebrow">Hardware Design</p>
      <h2 class="project-gallery__title">Electrical Impedance Tomography Hardware Development</h2>
    </div>
  </a>

  <a class="project-gallery__card" href="#pneumoclip">
    <div class="project-gallery__thumb">
      <img src="/images/projects/pneumoclip.png" alt="Stylized chest X-ray anomaly detection interface">
    </div>
    <div class="project-gallery__body">
      <p class="project-gallery__eyebrow">Medical Vision-Language Model</p>
      <h2 class="project-gallery__title">PneumoCLIP: Contrastive Vision-Language Model for Pneumothorax Detection in Chest X-rays</h2>
    </div>
  </a>

  <a class="project-gallery__card" href="#tennis">
    <div class="project-gallery__thumb">
      <img src="/images/projects/tennis-1.png" alt="Stylized chest X-ray anomaly detection interface">
    </div>
    <div class="project-gallery__body">
      <p class="project-gallery__eyebrow">Computer Vision</p>
      <h2 class="project-gallery__title">LLM-Driven Tennis Coaching System for Personalized Skill Improvement</h2>
    </div>
  </a>

  <a class="project-gallery__card" href="#gui-agent">
    <div class="project-gallery__thumb">
      <img src="/images/projects/gui-agent-demo.png" alt="Stylized desktop interface operated by a multimodal GUI agent">
    </div>
    <div class="project-gallery__body">
      <p class="project-gallery__eyebrow">Multimodal Agents</p>
      <h2 class="project-gallery__title">Autonomous GUI Interaction</h2>
    </div>
  </a>

  <a class="project-gallery__card" href="#selfsupervision">
    <div class="project-gallery__thumb">
      <img src="/images/projects/selfsupervision.png" alt="Comparison of reconstructed images from the self-supervised demosaicing pipeline">
    </div>
    <div class="project-gallery__body">
      <p class="project-gallery__eyebrow">Image Processing</p>
      <h2 class="project-gallery__title">Self-Supervised Image Demosaicing</h2>
    </div>
  </a>

  <a class="project-gallery__card project-gallery__card--has-video" href="#SoundSourceLocation">
    <div class="project-gallery__thumb">
      <img src="/images/projects/SoundSourceLocation-device.jpg" alt="Media coming soon">
      <span class="project-gallery__play-label">Includes video</span>
    </div>
    <div class="project-gallery__body">
      <p class="project-gallery__eyebrow">Embedded System</p>
      <h2 class="project-gallery__title">Sound Source Location Device</h2>
    </div>
  </a>

  <a class="project-gallery__card project-gallery__card--has-video" href="#ReuleauxTriangle">
    <div class="project-gallery__thumb">
      <img src="/images/projects/ReuleauxTriangle.png" alt="Stylized desktop interface operated by a multimodal GUI agent">
      <span class="project-gallery__play-label">Includes video</span>
    </div>
    <div class="project-gallery__body">
      <p class="project-gallery__eyebrow">Embedded System</p>
      <h2 class="project-gallery__title">Self-Balancing Reuleaux Triangle</h2>
    </div>
  </a>

  <a class="project-gallery__card project-gallery__card--has-video" href="#Two-Wheeled_Remote-Control_Car">
    <div class="project-gallery__thumb">
      <img src="/images/projects/Two-Wheeled_Remote-Control_Car.png" alt="Stylized desktop interface operated by a multimodal GUI agent">
      <span class="project-gallery__play-label">Includes video</span>
    </div>
    <div class="project-gallery__body">
      <p class="project-gallery__eyebrow">Embedded System</p>
      <h2 class="project-gallery__title">Self-Balancing Two-Wheeled Remote-Control Car</h2>
    </div>
  </a>
</section>

<section class="project-detail" id="eitboard" aria-label="Electrical impedance tomography hardware development project details">
  <div class="project-detail__panel">
    <a class="project-detail__close project-detail__close--floating" href="#projects">Close</a>
    <div class="project-detail__media">
      <div class="project-carousel" aria-label="Electrical impedance tomography hardware development media gallery">
        <div class="project-carousel__track">
          <div class="project-carousel__slide is-active">
            <img src="/images/projects/EITDevelopment.png" alt="Rendered electrical impedance tomography hardware boards from EIT V5 through Compact V4">
          </div>
        </div>
        <button class="project-carousel__control project-carousel__control--prev" type="button" aria-label="Previous media">&#8249;</button>
        <button class="project-carousel__control project-carousel__control--next" type="button" aria-label="Next media">&#8250;</button>
        <div class="project-carousel__dots" aria-label="Media selection"></div>
      </div>
    </div>
    <div class="project-detail__content">
      <div class="project-detail__topline">
        <div>
          <p class="publication-card__venue">Hardware Design</p>
          <h2 class="project-detail__title">Electrical Impedance Tomography Hardware Development</h2>
        </div>
        <a class="project-detail__close" href="#projects">Close</a>
      </div>
      <p class="project-detail__text">This project develops a series of custom electrical impedance tomography (EIT) acquisition boards for high-speed, reconfigurable, and multimodal physiological sensing. The v1 board is built around the AD5941 analog front end and a Teensy 4.0 microcontroller. Two MAX14661 analog multiplexers allow each excitation and measurement terminal to be dynamically connected to any of 16 electrode pins, supporting flexible measurement configurations. The system performs high-precision impedance acquisition at a sampling rate of up to 1000 Hz.</p>
      <p class="project-detail__text">The v2 board replaces the Teensy 4.0 with an ESP32-S3, enabling wireless data transmission over Wi-Fi and improving support for multimodal sensing. Seven additional pins are exposed for connecting a vibration pickup unit (VPU). By leveraging FreeRTOS and the ESP32-S3’s dual-core architecture, the board simultaneously performs impedance measurements at 1000 Hz and acquires VPU signals at 96 kHz, while maintaining synchronized data collection across the two sensing modalities.</p>
      <p class="project-detail__text">The v3 board extends the previous design with four-wire EIT measurement, separating current injection and voltage sensing paths to reduce the influence of electrode and contact impedance. It also provides eight expansion interfaces for connecting external sensors and peripherals, making the platform more adaptable to different wearable and physiological sensing applications.</p>
      <div class="publication-card__actions">
        <span class="publication-card__pill publication-card__pill--muted">Electrical Impedance Tomography</span>
        <span class="publication-card__pill publication-card__pill--muted">2025-2026</span>
      </div>
    </div>
  </div>
</section>

<section class="project-detail" id="pneumoclip" aria-label="PneumoCLIP project details">
  <div class="project-detail__panel">
    <a class="project-detail__close project-detail__close--floating" href="#projects">Close</a>
    <div class="project-detail__media">
      <div class="project-carousel" aria-label="PneumoCLIP media gallery">
        <div class="project-carousel__track">
          <div class="project-carousel__slide is-active">
            <img src="/images/projects/pneumoclip.png" alt="PneumoCLIP detection and localization results">
          </div>
          <div class="project-carousel__slide is-active">
            <img src="/images/projects/pneumoclip-poster.png" alt="PneumoCLIP detection and localization results">
          </div>
        </div>
        <button class="project-carousel__control project-carousel__control--prev" type="button" aria-label="Previous media">&#8249;</button>
        <button class="project-carousel__control project-carousel__control--next" type="button" aria-label="Next media">&#8250;</button>
        <div class="project-carousel__dots" aria-label="Media selection"></div>
      </div>
    </div>
    <div class="project-detail__content">
      <div class="project-detail__topline">
        <div>
          <p class="publication-card__venue">EECS 598 Foundation of Language Model, Course Project</p>
          <h2 class="project-detail__title">PneumoCLIP: Contrastive Vision-Language Model for Pneumothorax Detection in Chest X-rays</h2>
        </div>
        <a class="project-detail__close" href="#projects">Close</a>
      </div>
      <p class="project-detail__text">This project presents PneumoCLIP, a zero-shot vision–language framework for detecting and localizing pneumothorax in chest X-ray images. Pneumothorax can appear as subtle and spatially confined abnormalities, making it difficult for general-purpose models to identify without extensive task-specific annotations. PneumoCLIP addresses this challenge by combining the medically specialized CXR-CLIP foundation model with WinCLIP’s window-based anomaly detection framework, producing both image-level predictions and pixel-level localization maps without additional training or pixel-level supervision.</p>
      <p class="project-detail__text">The system first constructs textual prototypes for normal and pneumothorax conditions using multiple clinically relevant prompts, including descriptions of pleural air, lung collapse, and abnormal apical regions. CXR-CLIP encodes these descriptions and the input chest X-ray into a shared medical vision–language embedding space. To move beyond global classification, the image is analyzed through overlapping windows at multiple spatial scales. Each local feature is compared with the text-defined normal and abnormal prototypes using cosine similarity, and the resulting responses are aggregated into a dense anomaly map. This process allows the model to identify localized regions that are semantically associated with pneumothorax.</p>
      <p class="project-detail__text">The framework was evaluated on the unseen SIIM-ACR Pneumothorax dataset and compared with the original WinCLIP and the embedding-based PaDiM baseline. PneumoCLIP achieved an AUROC of 0.9090 and an F1 score of 0.6943 for anomaly classification, substantially outperforming both baselines. Qualitative results further show that its anomaly maps concentrate more consistently on clinically relevant pneumothorax regions while reducing scattered activations outside the lungs.</p>
      <div class="publication-card__actions">
        <span class="publication-card__pill publication-card__pill--muted">Medical Vision-Language Model</span>
        <span class="publication-card__pill publication-card__pill--muted">Zero-Shot Learning</span>
        <span class="publication-card__pill publication-card__pill--muted">Multimodal AI</span>
        <span class="publication-card__pill publication-card__pill--muted">2025</span>
      </div>
    </div>
  </div>
</section>

<section class="project-detail" id="tennis" aria-label="tennis details">
  <div class="project-detail__panel">
    <a class="project-detail__close project-detail__close--floating" href="#projects">Close</a>
    <div class="project-detail__media">
      <div class="project-carousel" aria-label="Tennis coaching system media gallery">
        <div class="project-carousel__track">
          <div class="project-carousel__slide is-active">
            <img src="/images/projects/tennis-1.png" alt="Tennis coaching system analysis example">
          </div>
          <div class="project-carousel__slide">
            <img src="/images/projects/tennis-2.png" alt="Beginner and expert tennis stroke comparison">
          </div>
          <div class="project-carousel__slide">
            <img src="/images/projects/tennis-alg.png" alt="Tennis coaching system processing pipeline">
          </div>
        </div>
        <button class="project-carousel__control project-carousel__control--prev" type="button" aria-label="Previous media">&#8249;</button>
        <button class="project-carousel__control project-carousel__control--next" type="button" aria-label="Next media">&#8250;</button>
        <div class="project-carousel__dots" aria-label="Media selection"></div>
      </div>
    </div>
    <div class="project-detail__content">
      <div class="project-detail__topline">
        <div>
          <p class="publication-card__venue">EECS 442 Computer Vision, Course Project</p>
          <h2 class="project-detail__title">LLM-Driven Tennis Coaching System for Personalized Skill Improvement</h2>
        </div>
        <a class="project-detail__close" href="#projects">Close</a>
      </div>
      <p class="project-detail__text">This project presents an end-to-end AI tennis coaching system that converts ordinary tennis videos into biomechanically grounded, personalized training feedback. The system analyzes a beginner player’s forehand alongside a viewpoint-matched expert demonstration, extracts body motion and joint-angle information, identifies important phases of the stroke, and uses a multimodal large language model to explain technical problems and generate actionable practice instructions.</p>
      <p class="project-detail__text">The processing pipeline begins by segmenting each video into individual forehand swings and estimating body landmarks with MediaPipe Pose for real-time analysis or Sports2D for higher-fidelity offline processing. Hampel interpolation and Butterworth filtering are applied to reduce landmark errors and smooth the resulting joint-angle trajectories. The system then selects eight representative keyframes using a combination of angle extrema, rapid angular changes, peak limb velocity, hitting-posture cues, and similarity to predefined motion templates. A minimum temporal separation between selected frames ensures that the keyframes cover distinct phases such as the backswing, contact, and follow-through.</p>
      <p class="project-detail__text">The selected keyframes and downsampled joint-angle sequences from both the beginner and expert are passed to a phase-aware LLM prompting module. The model compares corresponding joints throughout the stroke, flags deviations greater than a predefined threshold, and organizes its output into a technique summary, key problems, biomechanical causes and effects, corrections, and drills for the next practice session. Expert evaluation shows that side-view videos provide the most reliable feedback because joint trajectories and racket-arm coordination are more visible, while back-view performance is reduced by body occlusion and the limitations of two-dimensional pose estimation.</p>
      <div class="publication-card__actions">
        <span class="publication-card__pill publication-card__pill--muted">Multimodal LLM</span>
        <span class="publication-card__pill publication-card__pill--muted">2025</span>
      </div>
    </div>
  </div>
</section>

<section class="project-detail" id="gui-agent" aria-label="Autonomous GUI interaction project details">
  <div class="project-detail__panel">
    <a class="project-detail__close project-detail__close--floating" href="#projects">Close</a>
    <div class="project-detail__media">
      <div class="project-carousel" aria-label="GUI agent media gallery">
        <div class="project-carousel__track">
          <div class="project-carousel__slide">
            <img src="/images/projects/gui-agent-pipeline.png" alt="Planner, memory, executor, and judger pipeline">
          </div>
          <div class="project-carousel__slide is-active">
            <img src="/images/projects/gui-agent-demo.png" alt="GUI agent interacting with a desktop application">
          </div>
          <div class="project-carousel__slide is-active">
            <img src="/images/projects/gui-agent-demo_2.png" alt="GUI agent interacting with a desktop application">
          </div>
        </div>
        <button class="project-carousel__control project-carousel__control--prev" type="button" aria-label="Previous media">&#8249;</button>
        <button class="project-carousel__control project-carousel__control--next" type="button" aria-label="Next media">&#8250;</button>
        <div class="project-carousel__dots" aria-label="Media selection"></div>
      </div>
    </div>
    <div class="project-detail__content">
      <div class="project-detail__topline">
        <div>
          <p class="publication-card__venue">EECS 545 Machine Learning, Course Project</p>
          <h2 class="project-detail__title">Multimodal Agents for Autonomous Interaction with Graphical User Interfaces</h2>
        </div>
        <a class="project-detail__close" href="#projects">Close</a>
      </div>
      <p class="project-detail__text">This project develops a multimodal LLM agent for autonomously completing multi-step tasks across macOS applications. The system consists of four coordinated components: a Planner that decomposes high-level requests into executable subtasks, an Agent Memory that maintains interface context and execution history, an Executor that performs mouse and keyboard operations, and a Judger that verifies task progress. To improve GUI grounding, the Executor extracts a DOM-like accessibility tree through the macOS Accessibility API and pairs it with a screenshot annotated with the bounding boxes of interactive elements. Together, the structured interface representation and visual context allow the agent to associate semantic controls with accurate screen coordinates without fine-tuning the underlying language model.</p>
      <p class="project-detail__text">A representative task demonstrates how the agent searches for a specified Apple Watch and navigates to a matching product page. The Planner divides the request into sequential actions, while the Executor locates the search field, enters the product description, submits the query, and selects a relevant result. After an intermediate action leads to an unexpected interface state, the Judger detects the mismatch and requests re-planning rather than continuing with an invalid sequence. The agent then refreshes its GUI representation, generates corrected actions, and successfully reaches the target page. This closed-loop process allows the system to recover from visual changes, navigation errors, and inaccurate intermediate observations.</p>
      <p class="project-detail__text">Mouse-click trajectories across several GUI tasks further illustrate the benefit of combining the accessibility tree with the annotated screenshot. The proposed framework frequently identifies the correct interface element in a single attempt, while a vision-only ScreenAgent baseline produces multiple scattered clicks before reaching the target. Across the evaluation dataset, the complete system reduces the average clicking error from 209.87 pixels to 114.63 pixels and achieves exact target coordinates in 52.68% of the tested actions. Ablation experiments show that the accessibility tree provides precise structural and semantic grounding, while the screenshot remains necessary for visually defined elements such as icons and images.</p>
      <div class="publication-card__actions">
        <span class="publication-card__pill publication-card__pill--muted">LLM Agent</span>
        <span class="publication-card__pill publication-card__pill--muted">2025</span>
      </div>
    </div>
  </div>
</section>

<section class="project-detail" id="selfsupervision" aria-label="Self-Supervised Image Demosaicing project details">
  <div class="project-detail__panel">
    <a class="project-detail__close project-detail__close--floating" href="#projects">Close</a>
    <div class="project-detail__media">
      <div class="project-carousel" aria-label="Demosaicing media gallery">
        <div class="project-carousel__track">
          <div class="project-carousel__slide is-active">
            <img src="/images/projects/selfsupervision.png" alt="Visual comparison of self-supervised image demosaicing results">
          </div>
        </div>
        <button class="project-carousel__control project-carousel__control--prev" type="button" aria-label="Previous media">&#8249;</button>
        <button class="project-carousel__control project-carousel__control--next" type="button" aria-label="Next media">&#8250;</button>
        <div class="project-carousel__dots" aria-label="Media selection"></div>
      </div>
    </div>
    <div class="project-detail__content">
      <div class="project-detail__topline">
        <div>
          <p class="publication-card__venue">EECS 556: Image Processing, Course Project</p>
          <h2 class="project-detail__title">Self-Supervised Image Demosaicing</h2>
        </div>
        <a class="project-detail__close" href="#projects">Close</a>
      </div>
      <p class="project-detail__text">This project presents a fully self-supervised image demosaicing pipeline that reconstructs complete RGB images from Bayer color filter array measurements without requiring paired clean ground-truth images. The pipeline first applies a high-quality cross-channel interpolator to the incomplete CFA input, producing an initial RGB reconstruction containing interpolation artifacts such as false colors, zipper patterns, and edge distortions. These artifacts are treated as unknown image-dependent noise, converting the demosaicing problem into an interpolation–denoising task.</p>
      <p class="project-detail__text">A Blind2Unblind-based U-Net is then trained through global masking and self-supervised reconstruction. Multiple complementary masks hide different pixel positions within each local Bayer cell, and the network learns to recover the missing values from surrounding spatial and cross-channel information. To prevent the masking process from discarding valid sensor measurements, a pixel-wise Bayer value restoration strategy reinserts the originally captured red, green, or blue value at each CFA location before denoising. During inference, the trained network directly refines the interpolated RGB image, reducing artifacts while preserving edges, textures, and color details. The method was evaluated on Kodak, BSD300, and Set14 using PSNR, SSIM, LPIPS, and DISTS.</p>
      <div class="publication-card__actions">
        <span class="publication-card__pill publication-card__pill--muted">Self-Supervised Learning</span>
        <span class="publication-card__pill publication-card__pill--muted">Blind2Unblind</span>
        <span class="publication-card__pill publication-card__pill--muted">Bayer CFA</span>
        <span class="publication-card__pill publication-card__pill--muted">U-Net</span>
        <span class="publication-card__pill publication-card__pill--muted">2025</span>
      </div>
    </div>
  </div>
</section>

<section class="project-detail" id="SoundSourceLocation" aria-label="Autonomous GUI interaction project details">
  <div class="project-detail__panel">
    <a class="project-detail__close project-detail__close--floating" href="#projects">Close</a>
    <div class="project-detail__media">
      <div class="project-carousel" aria-label="Sound source location media gallery">
        <div class="project-carousel__track">
          <div class="project-carousel__slide is-active">
            <video controls playsinline preload="metadata" poster="/images/projects/SoundSourceLocation-device.jpg" src="/files/projects/SoundSourceLocation.mp4?v=4">
              Your browser does not support the video element.
            </video>
          </div>
          <div class="project-carousel__slide is-active">
            <img src="/images/projects/SoundSourceLocation-device.jpg" alt="Media coming soon">
          </div>
          <!-- <div class="project-carousel__slide is-active">
            <img src="/images/projects/SoundSourceLocation-plot.png" alt="Media coming soon">
          </div> -->
        </div>
        <button class="project-carousel__control project-carousel__control--prev" type="button" aria-label="Previous media">&#8249;</button>
        <button class="project-carousel__control project-carousel__control--next" type="button" aria-label="Next media">&#8250;</button>
        <div class="project-carousel__dots" aria-label="Media selection"></div>
      </div>
    </div>
    <div class="project-detail__content">
      <div class="project-detail__topline">
        <div>
          <p class="publication-card__venue">Embedded System</p>
          <h2 class="project-detail__title">Sound Source Location Device</h2>
        </div>
        <a class="project-detail__close" href="#projects">Close</a>
      </div>
      <p class="project-detail__text">This project presents a real-time sound source localization system based on a three-microphone array and a custom high-speed analog front end. The hardware integrates LTC6226 amplifiers, MAX40025C LVDS comparators, and AM26C32 differential receivers to amplify microphone signals, suppress interference, and convert acoustic transients into stable TTL trigger signals.</p>
      <p class="project-detail__text">An STM32G431 microcontroller captures microphone arrival times using four 16-bit hardware timers organized as two alternating 32-bit timestamp sequences, achieving microsecond-level timing while avoiding timer-overflow errors. The embedded firmware estimates the sound source distance and direction from inter-channel time differences, then controls a servo-mounted laser pointer and LCD to indicate the detected location in real time.</p>
      <div class="publication-card__actions">
        <span class="publication-card__pill publication-card__pill--muted">Sound Source Location</span>
        <span class="publication-card__pill publication-card__pill--muted">STM32G431</span>
        <span class="publication-card__pill publication-card__pill--muted">2023</span>
      </div>
    </div>
  </div>
</section>

<section class="project-detail" id="ReuleauxTriangle" aria-label="Self-Balancing Reuleaux Triangle details">
  <div class="project-detail__panel">
    <a class="project-detail__close project-detail__close--floating" href="#projects">Close</a>
    <div class="project-detail__media">
      <div class="project-carousel" aria-label="Reuleaux triangle media gallery">
        <div class="project-carousel__track">
          <div class="project-carousel__slide">
            <video controls playsinline preload="metadata" poster="/images/projects/ReuleauxTriangle.png" src="/files/projects/self-balancing-reuleaux-triangle-demo.mp4?v=4">
              Your browser does not support the video element.
            </video>
          </div>
          <div class="project-carousel__slide is-active">
            <img src="/images/projects/ReuleauxTriangle.png" alt="Self-balancing Reuleaux triangle prototype">
          </div>
        </div>
        <button class="project-carousel__control project-carousel__control--prev" type="button" aria-label="Previous media">&#8249;</button>
        <button class="project-carousel__control project-carousel__control--next" type="button" aria-label="Next media">&#8250;</button>
        <div class="project-carousel__dots" aria-label="Media selection"></div>
      </div>
    </div>
    <div class="project-detail__content">
      <div class="project-detail__topline">
        <div>
          <p class="publication-card__venue">Embedded System</p>
          <h2 class="project-detail__title">Self-Balancing Reuleaux Triangle</h2>
        </div>
        <a class="project-detail__close" href="#projects">Close</a>
      </div>
      <p class="project-detail__text">This project is a self-balancing Reuleaux triangle controlled by an ESP32-WROOM-32. An MPU6050 inertial measurement unit measures the structure's orientation and angular motion, while an AS5600 magnetic encoder provides rotational speed and position feedback from the motor-mounted reaction wheel. An L6234 motor driver controls the wheel motor.</p>
      <p class="project-detail__text">Accelerating or decelerating the reaction wheel generates an opposing torque that moves the triangular structure. The embedded controller combines the MPU6050 attitude measurements with the reaction-wheel feedback and applies a Linear Quadratic Regulator (LQR) to stabilize the structure around its upright equilibrium.</p>
      <div class="publication-card__actions">
        <span class="publication-card__pill publication-card__pill--muted">ESP32</span>
        <span class="publication-card__pill publication-card__pill--muted">LQR Control</span>
        <span class="publication-card__pill publication-card__pill--muted">2022</span>
      </div>
    </div>
  </div>
</section>

<section class="project-detail" id="Two-Wheeled_Remote-Control_Car" aria-label="Self-Balancing Two-Wheeled Remote-Control Car details">
  <div class="project-detail__panel">
    <a class="project-detail__close project-detail__close--floating" href="#projects">Close</a>
    <div class="project-detail__media">
      <div class="project-carousel" aria-label="Two-wheeled car media gallery">
        <div class="project-carousel__track">
          <div class="project-carousel__slide">
            <video controls playsinline preload="metadata" poster="/images/projects/Two-Wheeled_Remote-Control_Car.png" src="/files/projects/Self-Balancing_Two-Wheeled_Remote-Control_Car-demo.mov?v=4">
              Your browser does not support the video element.
            </video>
          </div>
          <div class="project-carousel__slide is-active">
            <img src="/images/projects/Two-Wheeled_Remote-Control_Car.png" alt="Self-balancing two-wheeled remote-control car">
          </div>
        </div>
        <button class="project-carousel__control project-carousel__control--prev" type="button" aria-label="Previous media">&#8249;</button>
        <button class="project-carousel__control project-carousel__control--next" type="button" aria-label="Next media">&#8250;</button>
        <div class="project-carousel__dots" aria-label="Media selection"></div>
      </div>
    </div>
    <div class="project-detail__content">
      <div class="project-detail__topline">
        <div>
          <p class="publication-card__venue">Embedded System</p>
          <h2 class="project-detail__title">Self-Balancing Two-Wheeled Remote-Control Car</h2>
        </div>
        <a class="project-detail__close" href="#projects">Close</a>
      </div>
      <p class="project-detail__text">This project is a two-wheeled self-balancing vehicle built around an STM32F103 microcontroller. An MPU6050 inertial measurement unit continuously measures the vehicle's tilt and angular motion, while a TB6612FNG dual motor driver controls the two DC motors.</p>
      <p class="project-detail__text">The embedded software uses closed-loop PID control to calculate real-time motor corrections and maintain the vehicle's upright balance. An HC-06 Bluetooth module provides wireless communication, allowing the vehicle to receive forward, backward, turning, and stop commands from a mobile phone.</p>
      <div class="publication-card__actions">
        <span class="publication-card__pill publication-card__pill--muted">STM32F103</span>
        <span class="publication-card__pill publication-card__pill--muted">PID Control</span>
        <span class="publication-card__pill publication-card__pill--muted">Bluetooth</span>
        <span class="publication-card__pill publication-card__pill--muted">2022</span>
      </div>
    </div>
  </div>
</section>

<script>
  document.addEventListener("DOMContentLoaded", function () {
    var projectScrollPosition = null;

    document.querySelectorAll(".project-carousel").forEach(function (carousel) {
      var slides = Array.from(carousel.querySelectorAll(".project-carousel__slide"));
      var previousButton = carousel.querySelector(".project-carousel__control--prev");
      var nextButton = carousel.querySelector(".project-carousel__control--next");
      var dotsContainer = carousel.querySelector(".project-carousel__dots");
      var currentIndex = 0;
      var touchStartX = 0;

      function playMuted(video) {
        video.muted = true;
        video.defaultMuted = true;
        video.playsInline = true;

        if (video.readyState === 0 || video.error) {
          video.load();
        }

        var playAttempt = video.play();
        if (playAttempt && typeof playAttempt.catch === "function") {
          playAttempt.catch(function () {});
        }
      }

      if (slides.length <= 1) {
        carousel.classList.add("is-single");
      }

      var dots = slides.map(function (_, index) {
        var dot = document.createElement("button");
        dot.type = "button";
        dot.className = "project-carousel__dot";
        dot.setAttribute("aria-label", "Show media " + (index + 1));
        dot.addEventListener("click", function () {
          showSlide(index);
        });
        dotsContainer.appendChild(dot);
        return dot;
      });

      function showSlide(index) {
        currentIndex = (index + slides.length) % slides.length;

        slides.forEach(function (slide, slideIndex) {
          var isActive = slideIndex === currentIndex;
          slide.classList.toggle("is-active", isActive);

          slide.querySelectorAll("video").forEach(function (video) {
            if (isActive) {
              if (slide.closest(".project-detail").classList.contains("is-open")) {
                playMuted(video);
              } else if (video.readyState === 0 || video.error) {
                video.load();
              }
            } else {
              video.pause();
            }
          });
        });

        dots.forEach(function (dot, dotIndex) {
          dot.classList.toggle("is-active", dotIndex === currentIndex);
          dot.setAttribute("aria-current", dotIndex === currentIndex ? "true" : "false");
        });
      }

      previousButton.addEventListener("click", function () {
        showSlide(currentIndex - 1);
      });

      nextButton.addEventListener("click", function () {
        showSlide(currentIndex + 1);
      });

      carousel.addEventListener("touchstart", function (event) {
        touchStartX = event.changedTouches[0].clientX;
      }, { passive: true });

      carousel.addEventListener("touchend", function (event) {
        var distance = event.changedTouches[0].clientX - touchStartX;
        if (Math.abs(distance) < 45) {
          return;
        }
        showSlide(currentIndex + (distance < 0 ? 1 : -1));
      }, { passive: true });

      carousel.showPrevious = function () {
        showSlide(currentIndex - 1);
      };
      carousel.showNext = function () {
        showSlide(currentIndex + 1);
      };

      showSlide(0);
    });

    function updateProjectVideos() {
      document.querySelectorAll(".project-detail video").forEach(function (video) {
        var isActive = video.closest(".project-detail").classList.contains("is-open");
        var isVisibleSlide = video.closest(".project-carousel__slide").classList.contains("is-active");

        if (isActive && isVisibleSlide) {
          video.muted = true;
          video.defaultMuted = true;
          video.playsInline = true;
          if (video.readyState === 0 || video.error) {
            video.load();
          }
          var playAttempt = video.play();
          if (playAttempt && typeof playAttempt.catch === "function") {
            playAttempt.catch(function () {});
          }
        } else {
          video.pause();
        }
      });
    }

    function restoreProjectScroll() {
      if (projectScrollPosition === null) {
        return;
      }

      requestAnimationFrame(function () {
        window.scrollTo(0, projectScrollPosition);
        requestAnimationFrame(function () {
          window.scrollTo(0, projectScrollPosition);
        });
      });
    }

    function lockProjectPage() {
      if (document.body.style.position === "fixed") {
        return;
      }

      document.body.style.position = "fixed";
      document.body.style.top = "-" + projectScrollPosition + "px";
      document.body.style.left = "0";
      document.body.style.right = "0";
      document.body.style.width = "100%";
    }

    function unlockProjectPage() {
      if (document.body.style.position !== "fixed") {
        return;
      }

      document.body.style.position = "";
      document.body.style.top = "";
      document.body.style.left = "";
      document.body.style.right = "";
      document.body.style.width = "";
      restoreProjectScroll();
    }

    function showProjectDetail(hash, shouldStoreScroll, shouldUpdateHistory) {
      var detail = document.getElementById(hash.replace("#", ""));
      if (!detail) {
        return;
      }

      if (shouldStoreScroll !== false) {
        projectScrollPosition = window.scrollY;
      } else if (projectScrollPosition === null) {
        projectScrollPosition = window.scrollY;
      }

      lockProjectPage();

      document.querySelectorAll(".project-detail.is-open").forEach(function (openDetail) {
        openDetail.classList.remove("is-open");
      });
      detail.classList.add("is-open");

      if (shouldUpdateHistory !== false) {
        history.pushState(null, "", hash);
      }

      updateProjectVideos();
    }

    function closeProjectDetail() {
      if (projectScrollPosition === null) {
        projectScrollPosition = window.scrollY;
      }

      history.pushState(null, "", window.location.pathname + window.location.search);
      document.querySelectorAll(".project-detail.is-open").forEach(function (detail) {
        detail.classList.remove("is-open");
      });
      updateProjectVideos();
      unlockProjectPage();
    }

    document.querySelectorAll(".project-gallery__card[href^='#']").forEach(function (card) {
      card.addEventListener("click", function (event) {
        var targetId = card.getAttribute("href").slice(1);
        if (!document.getElementById(targetId)) {
          return;
        }

        event.preventDefault();
        showProjectDetail("#" + targetId, true, true);
      });
    });

    document.querySelectorAll(".project-detail__close").forEach(function (closeButton) {
      closeButton.addEventListener("click", function (event) {
        event.preventDefault();
        closeProjectDetail();
      });
    });

    function syncProjectDetailFromHash() {
      if (window.location.hash && document.getElementById(window.location.hash.slice(1))) {
        showProjectDetail(window.location.hash, false, false);
      } else {
        document.querySelectorAll(".project-detail.is-open").forEach(function (detail) {
          detail.classList.remove("is-open");
        });
        unlockProjectPage();
      }
      updateProjectVideos();
    }

    window.addEventListener("hashchange", syncProjectDetailFromHash);
    window.addEventListener("popstate", syncProjectDetailFromHash);

    document.querySelectorAll(".project-detail").forEach(function (detail) {
      detail.addEventListener("click", function (event) {
        if (event.target === detail) {
          closeProjectDetail();
        }
      });
    });

    document.addEventListener("keydown", function (event) {
      var activeDetail = document.querySelector(".project-detail.is-open");
      if (!activeDetail) {
        return;
      }

      var carousel = activeDetail.querySelector(".project-carousel:not(.is-single)");
      if (!carousel) {
        return;
      }

      if (event.key === "ArrowLeft") {
        carousel.showPrevious();
      } else if (event.key === "ArrowRight") {
        carousel.showNext();
      }
    });
    if (window.location.hash && document.getElementById(window.location.hash.slice(1))) {
      showProjectDetail(window.location.hash, false, false);
    }
    updateProjectVideos();
  });
</script>
