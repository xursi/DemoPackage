# DemoPackage - Capsule for NOVAVISION

This demo package contains image processing executors that demonstrate the usage of the Novavision SDK.

- **Package Github Repo:** https://github.com/novavision-ai/DemoPackage
- **What does your package do:** DemoPackage provides a single-image filtering executor (`SingleFilter`) that handles Gaussian blur and resizing, and a dual-image blending executor (`DualBlend`) that handles weighted composition and logo watermarking. Both executors feature dependent dropdowns with sub-field parameter binding to showcase dynamic configurations.

---

## Executors Overview

### 1. SingleFilter
Applies basic visual transformations to a single image.
* **Input:** `inputImage` (Image)
* **Output:** `outputImage` (Image)
* **Config:** `configFilterType` (Dependent Dropdown):
  * **GaussianFilter:**
    * `kernelSize` (TextInput, odd integer between 3 and 51)
    * `borderType` (DropdownList: `BORDER_DEFAULT`, `BORDER_REPLICATE`)
  * **ResizeFilter:**
    * `scale` (TextInput, float between 0.1 and 3.0)
    * `interpolation` (DropdownList: `INTER_LINEAR`, `INTER_NEAREST`)

### 2. DualBlend
Combines or processes two images together.
* **Inputs:** `inputImageA` (Image), `inputImageB` (Image)
* **Outputs:** `outputImageA` (Image), `outputImageB` (Image)
* **Config:** `configBlendType` (Dependent Dropdown):
  * **WeightedBlend:**
    * `alpha` (TextInput, float weight between 0.0 and 1.0)
    * `blendColor` (DropdownList: `Grayscale Blend` or `Color Blend`)
  * **WatermarkBlend:**
    * `logoScale` (TextInput, float watermark scale between 0.05 and 0.5)
    * `position` (DropdownList: `TOP_LEFT` or `BOTTOM_RIGHT`)
