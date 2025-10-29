import streamlit as st
import pickle

# 创建用户输入组件（保留性别组件，但不加入模型输入）
island = st.selectbox('企鹅栖息的岛屿', options=['托尔斯森岛', '比斯科普岛', '德里姆岛'])
sex = st.selectbox('性别', options=['雄性', '雌性'])
bill_length = st.number_input('喙的长度（毫米）', min_value=0.0)
bill_depth = st.number_input('喙的深度（毫米）', min_value=0.0)
flipper_length = st.number_input('翅膀的长度（毫米）', min_value=0.0)
body_mass = st.number_input('身体质量（克）', min_value=0.0)


# 岛屿特征编码
island_biscoe, island_dream, island_torgerson = 0, 0, 0
if island == '比斯科普岛':
    island_biscoe = 1
elif island == '德里姆岛':
    island_dream = 1
elif island == '托尔斯森岛':
    island_torgerson = 1


# 构造模型输入格式（仅保留训练时的7个特征：4个数值+3个岛屿编码）
format_data = [
    bill_length, bill_depth, flipper_length, body_mass,
    island_dream, island_torgerson, island_biscoe
]


# 加载模型与映射对象
with open('rfc_model.pkl', 'rb') as f:
    rfc_model = pickle.load(f)
with open('output_uniques.pkl', 'rb') as f:
    output_uniques_map = pickle.load(f)


# 模型预测并映射结果
predict_result_code = rfc_model.predict([format_data])
predict_result_species = output_uniques_map[predict_result_code[0]]


# 展示预测结果
st.write('根据您输入的数据，预测该企鹅的物种名称是：', predict_result_species)
