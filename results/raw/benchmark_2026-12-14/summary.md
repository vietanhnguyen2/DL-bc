### soict

| Model | Arch | Images | Params (M) | GFLOPs | mAP@0.5 | mAP@[.5:.95] | AP_small | Mean (ms/img) | P50 (ms) | P95 (ms) | P99 (ms) | FPS | Peak VRAM (MB) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| exp02_fcos_r50_fpn_soict | fcos | 681 | 36.25 | 371.3 | 0.9183 | 0.5997 | 0.2363 | 199.20 | 198.65 | 211.38 | 225.98 | 5.0 | 366 |
| exp05_retinanet_r50_fpn_soict | retinanet | 681 | 36.39 | 377.0 | 0.9135 | 0.5892 | 0.1950 | 188.79 | 185.84 | 206.06 | 241.58 | 5.3 | 367 |
| faster_rcnn_r50_fpn_imagenet_soict | faster_rcnn | 681 | 41.37 | 381.2 | 0.9041 | 0.5855 | 0.2194 | 160.93 | 160.76 | 167.77 | 170.86 | 6.2 | 504 |
| yolo26m_soict_coco_backbone_musgd | yolo26m | 681 | 21.78 | 157.4 | 0.8983 | 0.6146 | 0.2435 | 73.02 | 72.50 | 79.12 | 81.22 | 13.7 | 346 |

### ua_detrac

| Model | Arch | Images | Params (M) | GFLOPs | mAP@0.5 | mAP@[.5:.95] | AP_small | Mean (ms/img) | P50 (ms) | P95 (ms) | P99 (ms) | FPS | Peak VRAM (MB) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| exp02_fcos_r50_fpn | fcos | 5625 | 36.25 | 206.0 | 0.6852 | 0.4569 | 0.1232 | 124.55 | 124.21 | 136.08 | 142.12 | 8.0 | 266 |
| exp05_retinanet_r50_fpn | retinanet | 5625 | 36.39 | 209.1 | 0.6956 | 0.4415 | 0.1543 | 106.31 | 107.16 | 113.68 | 118.78 | 9.4 | 266 |
| faster_rcnn_r50_fpn_imagenet_ua_detrac | faster_rcnn | 5625 | 41.37 | 223.7 | 0.7194 | 0.4500 | 0.1653 | 96.44 | 96.12 | 100.89 | 103.35 | 10.4 | 364 |
| yolo26m_ua_detrac_coco_backbone_musgd | yolo26m | 5625 | 21.78 | 86.9 | 0.5689 | 0.4028 | 0.1839 | 41.29 | 41.22 | 43.60 | 44.91 | 24.2 | 233 |

Hardware: Tesla T4 | torch 2.11.0+cu130 | batch size 1 | fp32 | cudnn.benchmark=on | latency = model.predict (preprocess + forward + postprocess/NMS), image already on device, data loading excluded. GFLOPs = torch FlopCounterMode (2 FLOPs per multiply-add, NMS not counted).
