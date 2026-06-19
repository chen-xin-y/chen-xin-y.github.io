---
layout: archive
title: "Interesting Projects"
permalink: /interesting-projects/
author_profile: true
---

<section class="project-gallery" id="interesting-projects">
  <a class="project-gallery__card" href="#eitboard">
    <div class="project-gallery__thumb">
      <img src="/images/projects/pneumoclip.png" alt="Stylized chest X-ray anomaly detection interface">
    </div>
    <div class="project-gallery__body">
      <p class="project-gallery__eyebrow">Medical Vision-Language Modeling</p>
      <h2 class="project-gallery__title">EITBoard</h2>
    </div>
  </a>

  <a class="project-gallery__card" href="#pneumoclip">
    <div class="project-gallery__thumb">
      <img src="/images/projects/pneumoclip.png" alt="Stylized chest X-ray anomaly detection interface">
    </div>
    <div class="project-gallery__body">
      <p class="project-gallery__eyebrow">Medical Vision-Language Modeling</p>
      <h2 class="project-gallery__title">PneumoCLIP</h2>
    </div>
  </a>

  <a class="project-gallery__card" href="#tennis">
    <div class="project-gallery__thumb">
      <img src="/images/projects/pneumoclip.svg" alt="Stylized chest X-ray anomaly detection interface">
    </div>
    <div class="project-gallery__body">
      <p class="project-gallery__eyebrow">Medical Vision-Language Modeling</p>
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
      <p class="project-gallery__eyebrow">Computational Photography</p>
      <h2 class="project-gallery__title">Self-Supervised Image Demosaicing</h2>
    </div>
  </a>

  <a class="project-gallery__card" href="#SoundSourceLocation">
    <div class="project-gallery__thumb">
      <img src="/images/projects/pneumoclip.svg" alt="Stylized chest X-ray anomaly detection interface">
    </div>
    <div class="project-gallery__body">
      <p class="project-gallery__eyebrow">Embedded System</p>
      <h2 class="project-gallery__title">Sound Source Location</h2>
    </div>
  </a>

  <a class="project-gallery__card" href="#ReuleauxTriangle">
    <div class="project-gallery__thumb">
      <img src="/images/projects/ReuleauxTriangle.png" alt="Stylized desktop interface operated by a multimodal GUI agent">
    </div>
    <div class="project-gallery__body">
      <p class="project-gallery__eyebrow">Embedded System</p>
      <h2 class="project-gallery__title">Self-Balancing Reuleaux Triangle</h2>
    </div>
  </a>

  <a class="project-gallery__card" href="#Two-Wheeled_Remote-Control_Car">
    <div class="project-gallery__thumb">
      <img src="/images/projects/Two-Wheeled_Remote-Control_Car.png" alt="Stylized desktop interface operated by a multimodal GUI agent">
    </div>
    <div class="project-gallery__body">
      <p class="project-gallery__eyebrow">Embedded System</p>
      <h2 class="project-gallery__title">Self-Balancing Two-Wheeled Remote-Control Car</h2>
    </div>
  </a>
</section>

<section class="project-detail" id="pneumoclip" aria-label="PneumoCLIP project details">
  <div class="project-detail__panel">
    <div class="project-detail__media">
      <div class="project-detail__placeholder">Demo video pending</div>
      <!-- Replace the placeholder above with this when your video is ready:
      <video controls poster="/images/projects/pneumoclip.svg">
        <source src="/files/projects/pneumoclip-demo.mp4" type="video/mp4">
      </video>
      -->
    </div>
    <div class="project-detail__content">
      <div class="project-detail__topline">
        <div>
          <p class="publication-card__venue">Medical Vision-Language Modeling, 2025</p>
          <h2 class="project-detail__title">PneumoCLIP: Contrastive Vision-Language Model for Pneumothorax Detection in Chest X-rays</h2>
        </div>
        <a class="project-detail__close" href="#interesting-projects">Close</a>
      </div>
      <p class="project-detail__text">PneumoCLIP is a zero-shot pneumothorax detection and localization pipeline that combines CXR-CLIP with WinCLIP-style multi-scale window inference and medical prompt prototypes.</p>
      <p class="project-detail__text">The system achieved 0.9090 AUROC and 0.6943 F1-score on SIIM-ACR while generating pixel-level anomaly maps without pixel-level supervision.</p>
      <div class="publication-card__actions">
        <span class="publication-card__pill publication-card__pill--muted">CXR-CLIP</span>
        <span class="publication-card__pill publication-card__pill--muted">Zero-Shot</span>
        <span class="publication-card__pill publication-card__pill--muted">Localization</span>
      </div>
    </div>
  </div>
</section>

<section class="project-detail" id="gui-agent" aria-label="Autonomous GUI interaction project details">
  <div class="project-detail__panel">
    <div class="project-detail__media">
      <div class="project-detail__placeholder">Demo video pending</div>
      <!-- Replace the placeholder above with this when your video is ready:
      <video controls poster="/images/projects/gui-agent.svg">
        <source src="/files/projects/gui-agent-demo.mp4" type="video/mp4">
      </video>
      -->
    </div>
    <div class="project-detail__content">
      <div class="project-detail__topline">
        <div>
          <p class="publication-card__venue">Multimodal Agents, 2025</p>
          <h2 class="project-detail__title">Multimodal Agents for Autonomous Interaction with Graphical User Interfaces</h2>
        </div>
        <a class="project-detail__close" href="#interesting-projects">Close</a>
      </div>
      <p class="project-detail__text">This project explores a multimodal large language model agent for autonomously operating macOS applications through accessibility APIs.</p>
      <p class="project-detail__text">The framework uses Planner, Memory, Executor, and Judger components for dynamic task planning and self-correction during GUI interaction.</p>
      <div class="publication-card__actions">
        <span class="publication-card__pill publication-card__pill--muted">LLM Agent</span>
        <span class="publication-card__pill publication-card__pill--muted">macOS</span>
        <span class="publication-card__pill publication-card__pill--muted">Accessibility APIs</span>
      </div>
    </div>
  </div>
</section>

<section class="project-detail" id="selfsupervision" aria-label="Self-Supervised Image Demosaicing project details">
  <div class="project-detail__panel">
    <div class="project-detail__media">
      <img src="/images/projects/selfsupervision.png" alt="Visual comparison of self-supervised image demosaicing results">
    </div>
    <div class="project-detail__content">
      <div class="project-detail__topline">
        <div>
          <p class="publication-card__venue">EECS 556: Image Processing, 2025</p>
          <h2 class="project-detail__title">Self-Supervised Image Demosaicing</h2>
        </div>
        <a class="project-detail__close" href="#interesting-projects">Close</a>
      </div>
      <p class="project-detail__text">This project presents a fully self-supervised image demosaicing pipeline that reconstructs full-resolution RGB images from Bayer color filter array observations without requiring paired ground-truth training data. We formulate demosaicing as an interpolation-denoising problem: a conventional interpolator first produces an imperfect RGB image, and a Blind2Unblind-based U-Net then learns to remove interpolation artifacts through self-supervised masking.</p>
      <p class="project-detail__text">The enhanced pipeline combines a high-quality cross-channel interpolator with Pixel-wise Bayer Value Restoration, which preserves measured CFA values during masked training. Evaluated on Kodak24, BSD300, and Set14 using PSNR, SSIM, LPIPS, and DISTS, the method improved edge detail, color accuracy, and perceptual quality. On Kodak24, the enhanced model achieved 34.49 dB PSNR and 0.970 SSIM.</p>
      <div class="publication-card__actions">
        <span class="publication-card__pill publication-card__pill--muted">Self-Supervised Learning</span>
        <span class="publication-card__pill publication-card__pill--muted">Blind2Unblind</span>
        <span class="publication-card__pill publication-card__pill--muted">Bayer CFA</span>
        <span class="publication-card__pill publication-card__pill--muted">U-Net</span>
      </div>
    </div>
  </div>
</section>

<section class="project-detail" id="SoundSourceLocation" aria-label="Autonomous GUI interaction project details">
  <div class="project-detail__panel">
    <div class="project-detail__media">
      <div class="project-detail__placeholder">Demo video pending</div>
      <!-- Replace the placeholder above with this when your video is ready:
      <video controls poster="/images/projects/gui-agent.svg">
        <source src="/files/projects/gui-agent-demo.mp4" type="video/mp4">
      </video>
      -->
    </div>
    <div class="project-detail__content">
      <div class="project-detail__topline">
        <div>
          <p class="publication-card__venue">Embedded System</p>
          <h2 class="project-detail__title">Multimodal Agents for Autonomous Interaction with Graphical User Interfaces</h2>
        </div>
        <a class="project-detail__close" href="#interesting-projects">Close</a>
      </div>
      <p class="project-detail__text">This project explores a multimodal large language model agent for autonomously operating macOS applications through accessibility APIs.</p>
      <p class="project-detail__text">The framework uses Planner, Memory, Executor, and Judger components for dynamic task planning and self-correction during GUI interaction.</p>
      <div class="publication-card__actions">
        <span class="publication-card__pill publication-card__pill--muted">LLM Agent</span>
        <span class="publication-card__pill publication-card__pill--muted">macOS</span>
        <span class="publication-card__pill publication-card__pill--muted">Accessibility APIs</span>
      </div>
    </div>
  </div>
</section>

<section class="project-detail" id="ReuleauxTriangle" aria-label="Self-Balancing Reuleaux Triangle details">
  <div class="project-detail__panel">
    <div class="project-detail__media">
      <!-- <div class="project-detail__placeholder">Demo video pending</div> -->
      <!-- Replace the placeholder above with this when your video is ready: -->
      <video controls playsinline preload="metadata" poster="/images/projects/ReuleauxTriangle.png" src="/files/projects/self-balancing-reuleaux-triangle-demo.mp4?v=3">
        Your browser does not support the video element.
      </video>
    </div>
    <div class="project-detail__content">
      <div class="project-detail__topline">
        <div>
          <p class="publication-card__venue">Embedded System</p>
          <h2 class="project-detail__title">Self-Balancing Reuleaux Triangle</h2>
        </div>
        <a class="project-detail__close" href="#interesting-projects">Close</a>
      </div>
      <p class="project-detail__text">This project is a self-balancing Reuleaux triangle controlled by an ESP32-WROOM-32. An MPU6050 inertial measurement unit measures the structure's orientation and angular motion, while an AS5600 magnetic encoder provides rotational speed and position feedback from the motor-mounted reaction wheel. An L6234 motor driver controls the wheel motor.</p>
      <p class="project-detail__text">Accelerating or decelerating the reaction wheel generates an opposing torque that moves the triangular structure. The embedded controller combines the MPU6050 attitude measurements with the reaction-wheel feedback and applies a Linear Quadratic Regulator (LQR) to stabilize the structure around its upright equilibrium.</p>
      <div class="publication-card__actions">
        <span class="publication-card__pill publication-card__pill--muted">ESP32-WROOM-32</span>
        <span class="publication-card__pill publication-card__pill--muted">LQR Control</span>
        <span class="publication-card__pill publication-card__pill--muted">Reaction Wheel</span>
        <span class="publication-card__pill publication-card__pill--muted">MPU6050</span>
        <span class="publication-card__pill publication-card__pill--muted">AS5600</span>
        <span class="publication-card__pill publication-card__pill--muted">L6234</span>
      </div>
    </div>
  </div>
</section>

<section class="project-detail" id="Two-Wheeled_Remote-Control_Car" aria-label="Self-Balancing Two-Wheeled Remote-Control Car details">
  <div class="project-detail__panel">
    <div class="project-detail__media">
      <!-- <div class="project-detail__placeholder">Demo video pending</div> -->
      <!-- Replace the placeholder above with this when your video is ready: -->
      <video controls playsinline preload="metadata" poster="/images/projects/Two-Wheeled_Remote-Control_Car.png" src="/files/projects/Self-Balancing_Two-Wheeled_Remote-Control_Car-demo.mov?v=3">
        Your browser does not support the video element.
      </video>
    </div>
    <div class="project-detail__content">
      <div class="project-detail__topline">
        <div>
          <p class="publication-card__venue">Embedded System</p>
          <h2 class="project-detail__title">Self-Balancing Two-Wheeled Remote-Control Car</h2>
        </div>
        <a class="project-detail__close" href="#interesting-projects">Close</a>
      </div>
      <p class="project-detail__text">This project is a two-wheeled self-balancing vehicle built around an STM32F103 microcontroller. An MPU6050 inertial measurement unit continuously measures the vehicle's tilt and angular motion, while a TB6612FNG dual motor driver controls the two DC motors.</p>
      <p class="project-detail__text">The embedded software uses closed-loop PID control to calculate real-time motor corrections and maintain the vehicle's upright balance. An HC-06 Bluetooth module provides wireless communication, allowing the vehicle to receive forward, backward, turning, and stop commands from a mobile phone.</p>
      <div class="publication-card__actions">
        <span class="publication-card__pill publication-card__pill--muted">STM32F103</span>
        <span class="publication-card__pill publication-card__pill--muted">PID Control</span>
        <span class="publication-card__pill publication-card__pill--muted">MPU6050</span>
        <span class="publication-card__pill publication-card__pill--muted">TB6612FNG</span>
        <span class="publication-card__pill publication-card__pill--muted">HC-06 Bluetooth</span>
      </div>
    </div>
  </div>
</section>

<script>
  document.addEventListener("DOMContentLoaded", function () {
    function updateProjectVideos() {
      document.querySelectorAll(".project-detail video").forEach(function (video) {
        var isActive = video.closest(".project-detail").matches(":target");

        if (isActive) {
          if (video.readyState === 0 || video.error) {
            video.load();
          }
        } else {
          video.pause();
        }
      });
    }

    window.addEventListener("hashchange", updateProjectVideos);
    updateProjectVideos();
  });
</script>
