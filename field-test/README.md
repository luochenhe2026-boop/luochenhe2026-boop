[Home](../README.md) · [中文主页](../README.zh-CN.md)

# Choosing a leaf classifier for field images

Would the same classifier win on both crops? I trained ResNet-18 and MobileNetV3-Small in PyTorch with two training methods on two crops. Each of the eight configurations used three random seeds, for **24 training runs**. I compared the mean accuracy across seeds.

![ResNet-18 field accuracy relative to MobileNetV3-Small](gap.svg)

| Standard training | Lab accuracy, both models | Field accuracy difference¹ |
| --- | ---: | ---: |
| Apple | >99% | +8.3 pp |
| Grape | >99% | −13.8 pp |

¹ ResNet-18 minus MobileNetV3-Small in percentage points. These are differences between models on field images, not drops from lab accuracy.

**Decision.** For the tested field data, I would shortlist ResNet-18 for apple and MobileNetV3-Small for grape. Before deploying either, I would test images from another site and inspect errors by disease class. The averages alone cannot establish statistical significance.

## 田间叶片分类实验

两种作物 × 两个模型 × 两种训练方法 × 三个随机种子，共 24 次训练。上表只展示常规训练的结果，差值按 ResNet-18 减去 MobileNetV3-Small 计算。正值表示前者领先，负值表示后者领先。换到新的采集地点，还需要按病害类别检查误判。

This case shares aggregate results only. Training data and weights are not included.
