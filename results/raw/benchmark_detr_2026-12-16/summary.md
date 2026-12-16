### soict

| Model | Arch | Images | Params (M) | GFLOPs | mAP@0.5 | mAP@[.5:.95] | AP_small | Mean (ms/img) | P50 (ms) | P95 (ms) | P99 (ms) | FPS | Peak VRAM (MB) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| exp03_detr_r50_soict | detr | 681 | 41.56 | N/A | 0.8153 | 0.4496 | 0.0945 | 26.11 | 26.14 | 27.64 | 27.77 | 38.3 | 401 |

### ua_detrac

| Model | Arch | Images | Params (M) | GFLOPs | mAP@0.5 | mAP@[.5:.95] | AP_small | Mean (ms/img) | P50 (ms) | P95 (ms) | P99 (ms) | FPS | Peak VRAM (MB) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| exp03_detr_r50 | detr | 5625 | 41.56 | N/A | 0.3229 | 0.1190 | 0.0058 | 22.04 | 22.18 | 23.28 | 23.49 | 45.4 | 299 |

Hardware: NVIDIA RTX PRO 6000 Blackwell Workstation Edition | torch 2.9.1+cu128 | batch size 1 | fp32 | cudnn.benchmark=on | latency = model.predict (preprocess + forward + postprocess/NMS), image already on device, data loading excluded. GFLOPs = torch FlopCounterMode (2 FLOPs per multiply-add, NMS not counted).
