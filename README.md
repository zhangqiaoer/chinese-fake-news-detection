# Chinese Fake News Detection 中文新闻分类与检测系统

面向中文新闻文本的分类演示系统，使用中文 BERT 与 TextCNN 预测文本类别。项目包含 Gradio 推理界面、Django REST API、Vue 管理界面及模型训练 Notebook。分类结果可用于辅助筛查，新闻事实仍需通过独立来源核验。

## 整体技术架构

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

前端第三方许可见 [Web/LICENSE](Web/LICENSE)。
