# PP-OCRv6 全系列权重镜像（GitHub 源码包分发）

[PaddlePaddle PP-OCRv6](https://huggingface.co/PaddlePaddle)（PaddleOCR 3.x 新一代 OCR 模型，apache-2.0，支持中英文/繁体识别）官方全部 6 个 safetensors 变体的镜像，用于无法直连 HuggingFace 的内网环境。

## 内容清单（6 变体 × 5 文件，共 30 个模型文件）
- 识别模型（rec，支持简体/繁体/英文/日文识别）：
  - `medium_rec/` — 73MB，精度最高（34.5M 参数）
  - `small_rec/` — 20MB，均衡
  - `tiny_rec/` — 4.3MB，端侧/极速
- 检测模型（det，文本行检测）：
  - `medium_det/` — 84MB
  - `small_det/` — 9.5MB
  - `tiny_det/` — 1.7MB
- 每个变体目录含：model.safetensors + config.json + inference.yml + preprocessor_config.json + 原版 README.md

## 校验
解压后在目录执行 `python3 verify_manifest.py`（Python3 标准库，无需联网），自动核对 MANIFEST.json 里全部 30 个文件的 sha256 + 字节数。

## 使用提示
所有文件均 <100MB，无需分块合并；配合 PaddleOCR 3.x（`pip install paddleocr`）把对应变体目录作为 `text_detection_model_dir` / `text_recognition_model_dir` 加载即可。
