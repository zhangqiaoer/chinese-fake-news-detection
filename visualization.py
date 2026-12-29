import streamlit as st
import pandas as pd
from streamlit_echarts import st_echarts
import numpy as np

# 设置页面标题
st.set_page_config(page_title="新闻数据可视化分析", layout="wide")

# 读取数据
@st.cache_data
def load_data():
    df = pd.read_csv('train.csv')
    return df

df = load_data()

st.title("中文虚假新闻数据集可视化分析")

# 1. 真假新闻分布
def plot_distribution():
    labels = ['真实新闻', '虚假新闻']
    # Convert values to native Python integers
    values = [int(x) for x in df['label'].value_counts().tolist()]
    
    option = {
        "title": {"text": "新闻真假分布", "left": "center"},
        "tooltip": {"trigger": "item"},
        "legend": {"orient": "vertical", "left": "left"},
        "series": [
            {
                "name": "新闻分布",
                "type": "pie",
                "radius": "50%",
                "data": [
                    {"value": values[0], "name": labels[0]},
                    {"value": values[1], "name": labels[1]},
                ],
                "emphasis": {
                    "itemStyle": {
                        "shadowBlur": 10,
                        "shadowOffsetX": 0,
                        "shadowColor": "rgba(0, 0, 0, 0.5)",
                    }
                },
            }
        ],
    }
    st_echarts(options=option, height="400px")

# 2. 文本长度分布
def plot_text_length():
    df['text_length'] = df['text'].str.len()
    
    true_lengths = df[df['label'] == 0]['text_length']
    fake_lengths = df[df['label'] == 1]['text_length']
    
    option = {
        "title": {"text": "新闻文本长度分布", "left": "center"},
        "tooltip": {"trigger": "axis"},
        "legend": {"data": ["真实新闻", "虚假新闻"], "top": "bottom"},
        "xAxis": {
            "type": "category",
            "data": ["0-50", "51-100", "101-150", "151-200", "200+"],
            "name": "文本长度"
        },
        "yAxis": {"type": "value", "name": "数量"},
        "series": [
            {
                "name": "真实新闻",
                "type": "bar",
                "data": [
                    int(len(true_lengths[true_lengths <= 50])),
                    int(len(true_lengths[(true_lengths > 50) & (true_lengths <= 100)])),
                    int(len(true_lengths[(true_lengths > 100) & (true_lengths <= 150)])),
                    int(len(true_lengths[(true_lengths > 150) & (true_lengths <= 200)])),
                    int(len(true_lengths[true_lengths > 200])),
                ],
            },
            {
                "name": "虚假新闻",
                "type": "bar",
                "data": [
                    int(len(fake_lengths[fake_lengths <= 50])),
                    int(len(fake_lengths[(fake_lengths > 50) & (fake_lengths <= 100)])),
                    int(len(fake_lengths[(fake_lengths > 100) & (fake_lengths <= 150)])),
                    int(len(fake_lengths[(fake_lengths > 150) & (fake_lengths <= 200)])),
                    int(len(fake_lengths[fake_lengths > 200])),
                ],
            },
        ],
    }
    st_echarts(options=option, height="400px")

# 3. 按月份统计新闻数量
def plot_news_by_time():
    # 提取包含年月的新闻
    pattern = r'(\d{1,2})月'
    df['month'] = df['text'].str.extract(pattern)
    df['month'] = pd.to_numeric(df['month'], errors='coerce')
    
    monthly_true = df[df['label'] == 0]['month'].value_counts().sort_index()
    monthly_fake = df[df['label'] == 1]['month'].value_counts().sort_index()
    
    months = list(range(1, 13))
    
    option = {
        "title": {"text": "月度新闻分布", "left": "center"},
        "tooltip": {"trigger": "axis"},
        "legend": {"data": ["真实新闻", "虚假新闻"], "top": "bottom"},
        "xAxis": {"type": "category", "data": months, "name": "月份"},
        "yAxis": {"type": "value", "name": "数量"},
        "series": [
            {
                "name": "真实新闻",
                "type": "line",
                "data": [int(monthly_true.get(m, 0)) for m in months],
                "smooth": True
            },
            {
                "name": "虚假新闻",
                "type": "line",
                "data": [int(monthly_fake.get(m, 0)) for m in months],
                "smooth": True
            }
        ]
    }
    st_echarts(options=option, height="400px")

# 布局
col1, col2 = st.columns(2)

with col1:
    plot_distribution()
    
with col2:
    plot_text_length()

st.markdown("---")
# plot_news_by_time()

# 显示一些基本统计信息
st.markdown("### 数据集基本统计")
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("总样本数", len(df))
    
with col2:
    st.metric("真实新闻数", len(df[df['label'] == 0]))
    
with col3:
    st.metric("虚假新闻数", len(df[df['label'] == 1]))