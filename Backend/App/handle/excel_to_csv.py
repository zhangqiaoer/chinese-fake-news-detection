import pandas as pd

# 读取Excel文件
df = pd.read_excel('data/train.xlsx')

# 将数据保存为CSV文件，确保使用UTF-8编码以正确处理中文
df.to_csv('train.csv', index=False, encoding='utf-8-sig')

print('✅ Excel文件已成功转换为CSV文件！')