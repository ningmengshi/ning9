# 导入Pandas库（用于数据处理）
import pandas as pd

# 设置输出对齐（解决中文显示错位问题）
pd.set_option('display.unicode.east_asian_width', True)

# 读取CSV文件（指定编码为gbk避免中文乱码）
penguin_df = pd.read_csv('penguins-chinese.csv', encoding='gbk')

penguin_df.dropna(inplace=True)
output=penguin_df['企鹅的种类']

features=penguin_df[['企鹅栖息的岛屿','喙的长度','喙的深度','翅膀的长度','身体质量','性别']]
features=pd.get_dummies(features)
output_codes,output_uniques=pd.factorize(output)

print('下面是去重后，目标输出变量的数据: ')
print(output_uniques)
print('下面是独热编码后，特征列的数据: ')
print(features.head())

# 导入需要的库
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pickle

# 读取数据集（处理中文编码）
penguin_df = pd.read_csv('penguins-chinese.csv', encoding='gbk')
# 去除缺失值
penguin_df = penguin_df.dropna()


# 定义特征列和目标输出列
# 特征列：选择数值型/类别型特征
features = penguin_df[['喙的长度', '喙的深度', '翅膀的长度', '身体质量', '企鹅栖息的岛屿']]
# 目标输出列：企鹅的种类
output = penguin_df['企鹅的种类']


# 对特征列进行独热编码（处理类别型特征）
features = pd.get_dummies(features)
# 将目标输出转为离散数值（方便模型识别）
output_codes, output_unique = pd.factorize(output)


# 划分训练集和测试集（训练集80%，测试集20%）
x_train, x_test, y_train, y_test = train_test_split(
    features, output_codes, train_size=0.8
)


# 构建随机森林分类器
rfc = RandomForestClassifier()
# 用训练集训练模型
rfc.fit(x_train, y_train)
# 用训练好的模型预测测试集
y_pred = rfc.predict(x_test)


# 计算并输出模型准确率
score = accuracy_score(y_test, y_pred)
with open ('rfc_model.pkl','wb') as f:
    pickle.dump(rfc,f)

with open('output_uniques.pkl','wb') as f:
    pickle.dump(output_uniques,f)

print('保存成功，已生成文件。')
