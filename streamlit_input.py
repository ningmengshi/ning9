import streamlit as st
import pickle
# 用户输入组件
island = st.selectbox('企鹅栖息的岛屿', options=['托尔斯森岛', '比斯科普岛', '梦岛'])
sex = st.selectbox('性别', options=['雄性', '雌性'])
bill_length = st.number_input('喙的长度（毫米）', min_value=0.0)
bill_depth = st.number_input('喙的深度（毫米）', min_value=0.0)
flipper_length = st.number_input('翅膀的长度（毫米）', min_value=0.0)
body_mass = st.number_input('身体质量（克）', min_value=0.0)

# 展示用户输入
st.write('用户输入的数据是：')
st.text([island, sex, bill_length, bill_depth, flipper_length, body_mass])

# 岛屿特征编码
island_dream = 0
island_torgerson = 0
island_biscoe = 0
if island == '比斯科普岛':
    island_biscoe = 1
elif island == '梦岛':
    island_dream = 1
elif island == '托尔斯森岛':
    island_torgerson = 1

# 性别特征编码
sex_female = 0
sex_male = 0
if sex == '雌性':
    sex_female = 1
elif sex == '雄性':
    sex_male = 1

# 展示预处理后的数据格式
st.write('转换为数据预处理的格式：')
format_data = [
    bill_length, bill_depth, flipper_length, body_mass,
    island_dream, island_torgerson, island_biscoe,
    sex_male, sex_female
]
st.text(format_data)

with open('rfc_model.pkl', 'rb') as f:
    rfc_model = pickle.load(f)

# 加载之前保存的类别映射对象
with open('output_uniques.pkl', 'rb') as f:
    output_uniques_map = pickle.load(f)


# （注：此处需结合之前的用户输入代码，获取format_data变量）


# 使用模型对格式化后的数据进行预测
predict_result_code = rfc_model.predict([format_data])
# 将类别代码映射到具体的类别名称
predict_result_species = output_uniques_map[predict_result_code[0]]

# 展示预测结果
st.write('根据您输入的数据，预测该企鹅的物种名称是：', predict_result_species)
