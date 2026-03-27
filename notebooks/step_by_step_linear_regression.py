import numpy as np
import pandas as pd

print("="*60)
print("脱掉 Keras 的外衣：一步步看真实的数据是怎么计算的")
print("="*60)

# 1. 真实数据
data = {
    'rooms': [1, 2, 3, 4, 5],
    'price': [110, 190, 310, 390, 510]
}
dataset = pd.DataFrame(data)

print("\n--- 1. 前置准备：我们拥有的真实世界数据 (X:输入, Y:答案) ---")
for i in range(len(dataset)):
    print(f"数据 {i+1}: 房间数(X) = {dataset['rooms'][i]:.1f}, 真实价格(Y) = {dataset['price'][i]:.1f}")

# 2. 假设模型刚刚建立 (create_model 完毕)
# 一开始模型脑子空空，它随机猜了两个数字作为参数 (Weight 和 Bias)
w = 10.0  # 权重 (斜率)
b = 5.0   # 偏置 (截距)

print("\n--- 2. 模型初始状态：瞎蒙的公式 ---")
print("还记得原来的代码有句 keras.layers.Dense(units=1) 吗？")
print("它底下其实就是新建了一个带未知数 w 和 b 的公式：")
print(f"👉 【当前模型预测公式】：预测价格 = {w} * 房间数 + {b}")

# 3. 模拟送入第一条数据 (属于 train_model 的第一步)
print("\n--- 3. 拿出第 1 条数据送进模型算一下 ---")
x1 = dataset['rooms'][0]
y1_true = dataset['price'][0]

print(f"送入数据 X: {x1} 个房间")
# 这一步前向传播
y1_predict = w * x1 + b 
print(f"模型根据当前公式进行计算: 预测价格 = {w} * {x1} + {b} = {y1_predict}")

# 4. 模拟损失计算 (还记得 loss="mean_squared_error" 吗？)
print("\n--- 4. 计算刚才猜得有多离谱 (计算 Loss) ---")
# 这就是均方误差在底层的计算方法
error = y1_predict - y1_true
loss = error ** 2
print(f"真实答案是 {y1_true}，但模型算出来是 {y1_predict}")
print(f"差距是多少？ {y1_predict} - {y1_true} = {error}")
print(f"把差距变成正数并放大（算平方），得出 -> 当前的误差值 Loss = {loss}")

# 5. 模拟一次模型更新 (反向传播，也就是机器“学习”的过程)
print("\n--- 5. 模型开始自我反思，修改公式参数 ---")
print(f"因为刚才算出的误差值 {loss} 太大了！")
print("这时候优化器 optimizer=RMSprop 就起作用了，它通过一顿微积分计算，知道应该把参数调大。")
# 假设更新后的参数
w_new = 50.0
b_new = 15.0
print(f"于是，模型偷偷把脑子里的参数改成了: w = {w_new}, b = {b_new}")
print(f"👉 【新的模型预测公式】：预测价格 = {w_new} * 房间数 + {b_new}")

# 6. 用新公式再算一次
y1_predict_new = w_new * x1 + b_new
error_new = y1_predict_new - y1_true
loss_new = (error_new) ** 2
print(f"\n再次让模型用新公式算这套1个房间的房，预测价格 = {w_new} * {x1} + {b_new} = {y1_predict_new}")
print(f"再次计算误差值 Loss 变成了: {loss_new}")
print(f"你看！误差值比之前的 {loss} 小多了吧！这就叫【模型学到了东西】。")

print("\n" + "="*60)
print("【最终总结】：")
print("你之前看到的 model.fit() 在跑的几十个 Epochs 进度条，代表着什么？")
print("代表着这个模型，正在把你的成百上千条数据，疯狂重复上面这套流程：")
print("【放数据进去算】->【算误差】->【微调 w 和 b】->【放数据进去算】...")
print("直到最终它帮你找到一组最完美的 w=100, b=0。这些繁杂的计算，全都被 Keras 优雅地隐藏了。")
print("="*60)
