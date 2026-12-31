# Chinese Fake News Detection｜中文新闻文本分类与检测

![PyTorch](https://img.shields.io/badge/PyTorch-235585?style=flat-square) ![BERT](https://img.shields.io/badge/BERT-087E83?style=flat-square) ![TextCNN](https://img.shields.io/badge/TextCNN-6554A4?style=flat-square) ![Django](https://img.shields.io/badge/Django-98501C?style=flat-square)

输入一段中文新闻，系统如何把一串文字变成两个类别？本项目将 **中文 BERT 的上下文表示**与 **TextCNN 的多尺度卷积**结合起来，提供从训练、单条推理到记录管理的完整代码示例。

[推理实现](Backend/App/handle/gradio_interface.py) · [训练笔记](Backend/App/handle/train_model.ipynb) · [验证笔记](Backend/App/handle/train_test.ipynb)

> **读懂预测结果**　标签来自模型分类。界面上的百分比来自随机数，不能作为置信度使用。核实新闻事实仍需查阅原始来源。

## 目录

[从一条新闻开始](#从一条新闻开始) · [模型结构](#模型结构) · [服务与数据流](#服务与数据流) · [检测链路与核心实现](#检测链路与核心实现) · [项目目录](#项目目录) · [环境配置与启动](#环境配置与启动) · [使用与验证](#使用与验证) · [接口与故障排查](#接口与故障排查) · [训练与实验口径](#训练与实验口径)

---

## 从一条新闻开始

在 Gradio 中输入下面的虚构样例，观察输入检查、模型输出与历史记录。

> 市图书馆发布公告，本周六起，少儿阅览室开放时间延长至晚上八点。

| 尝试 | 可以观察什么 |
| --- | --- |
| 留空后提交 | 页面提示输入新闻内容 |
| 仅输入 `12345` | 中文字符检查拦截请求 |
| 提交上面的中文样例 | 加载模型后显示类别，历史区域写入本次结果 |
| 再次提交相同文本 | 可以单独观察展示分值的随机性 |

## 模型结构

```mermaid
flowchart LR
 T[中文文本] --> B[BERT 编码]
 B --> A[窗口 3]
 B --> C[窗口 4]
 B --> D[窗口 5]
 A & C & D --> P[各分支最大池化]
 P --> F[拼接 300 维特征]
 F --> L[二分类]
 classDef enc fill:#e2f1fc,stroke:#3875a3,color:#103853
 classDef conv fill:#e3f5ec,stroke:#368362,color:#174e3a
 class B,F enc
 class A,C,D conv
```

每个窗口沿序列扫描，保留响应最强的位置。模型将三个窗口各自的 100 个通道拼接后送入分类层。输入最长为 128 个 token，长文末尾的内容可能被截断。

## 服务与数据流

```mermaid
flowchart LR
    A[中文新闻文本] --> B[Gradio 推理界面]
    B --> C[文本预处理与分词]
    C --> D[BERT 与 TextCNN]
    D --> E[预测结果与检测历史]
    F[Vue 管理界面] --> G[Django REST API]
    G --> H[(SQLite)]
```

| 模块 | 实现 |
| --- | --- |
| 文本分类 | 中文输入检查、停用词处理、BERT 编码与 TextCNN 分类 |
| 管理接口 | Django REST Framework 提供用户注册、登录以及角色、用户资料和预测记录接口 |
| 管理界面 | Vue 3、TypeScript、Vite 和 Element Plus |
| 模型开发 | 训练与测试 Notebook、数据转换脚本 |
| 数据展示 | Streamlit 可视化脚本 |

## 检测链路与核心实现

1. Gradio 接收正文并检查空输入和中文字符。预处理使用 jieba 与本地停用词表。
2. BERT tokenizer 将文本截断或填充至 128 token，生成输入 ID 和注意力掩码。
3. 模型读取 BERT 最后一层隐藏状态，TextCNN 使用 3、4、5 三种窗口尺寸，每种 100 个卷积核。
4. 各卷积输出经过 ReLU 和最大池化，拼接后经过 Dropout 与全连接层，得到两个类别的输出。当前实现将类别 1 映射为“虚假新闻”，类别 0 映射为“真实新闻”。
5. Gradio 将文本、分类和界面分值写入本地检测历史。Django 的预测记录接口属于独立的管理链路。

**分值说明**　当前代码虽然计算 softmax，但界面显示的“置信度”由 86% 至 95% 区间随机生成。该字段只适用于观察演示界面，不能用于衡量模型准确率、概率校准或事实可信度。

## 项目目录

```text
Backend/
├── manage.py
├── Backend/        Django 配置与 URL 路由
└── App/
    ├── migrations/ 数据库迁移
    └── handle/     推理、训练和预处理代码
Web/                Vue 前端与 npm 锁文件
requirements.txt    Python 依赖
visualization.py    Streamlit 可视化入口
```

## 环境配置与启动

准备 Python 虚拟环境和 Node.js/npm。推理前，将获准使用的模型文件放在以下位置。

- `Backend/App/handle/bert-base-chinese/` 保存 BERT 配置、词表和基础权重。
- `Backend/App/handle/fake_news_bert_textcnn_model.pth` 保存与当前网络结构匹配的分类权重。
- 复现训练时按 Notebook 所用的路径准备授权数据。

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cd Backend
python manage.py migrate
python manage.py runserver --noreload
```

若需在重启之间保留签名会话，请在启动前通过环境变量设置固定的 `DJANGO_SECRET_KEY`。未设置时使用进程内生成的临时密钥。

Django 开发服务默认监听本机 8000 端口，Swagger 位于 `/swagger/`。后端现有代码在加载视图时启动 Gradio 线程，终端会打印界面地址。

另开终端，在项目根目录运行前端。

```bash
cd Web
cp .env.example .env.local
npm ci
npm run dev
```

可通过 `FND_BERT_MODEL` 与 `FND_MODEL_WEIGHTS` 指定模型和权重路径。默认路径以推理脚本的位置为准。

## 使用与验证

在 Gradio 文本框输入一段待核验的中文内容，提交后查看预测结果和历史记录。管理界面可配合 Django API 查看和管理预测记录。

本次整理已检查 Python 源码语法。模型精度、训练指标及服务联调结果待在配有授权模型和数据的环境复测。数据库、检测历史、训练数据和模型权重保留在本地。

## 接口与故障排查

| 接口 | 用途 |
| --- | --- |
| `/swagger/` | 浏览已有 Django API 文档 |
| `/register/`、`/login/` | 注册和登录 |
| `/role/`、`/profile/`、`/predict/` | 角色、用户资料和预测记录资源 |
| `/search/predict/` | 搜索预测记录 |

- 推理提示找不到分词器时，检查 `FND_BERT_MODEL` 指向的配置、词表和基础权重是否齐备。
- 权重加载报维度不匹配时，检查分类权重是否与当前 BERT 隐藏维度、卷积窗口和类别数一致。
- 管理界面无法请求后端时，先访问 Django 的 Swagger，再核对前端 `VITE_API_URL`。
- 检测历史会保存提交的文本。试用时请使用虚构或已获授权的数据。

## 训练与实验口径

训练 Notebook 包含验证集准确率计算。已保存的 Notebook 输出在发布前清除，当前仓库没有可核验的实验数值。重新训练时应记录数据来源、划分方式、模型与依赖版本，并报告验证集准确率和分类报告。复现实验所用数据和权重需自行获得授权。

前端第三方许可见 [Web/LICENSE](Web/LICENSE)。
