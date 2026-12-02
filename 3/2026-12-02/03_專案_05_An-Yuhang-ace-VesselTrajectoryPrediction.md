# GitHub 專案 05：An-Yuhang-ace/VesselTrajectoryPrediction

- 日期：2026-12-02
- URL：https://github.com/An-Yuhang-ace/VesselTrajectoryPrediction
- 描述：lstm-rnn, seq2seq model and attention-seq2seq model for vessel trajectory prediction.
- Stars：126  |  Forks：19  |  Language：Python
- License：
- Topics：attention-mechanism, lstm-model, seq2seq-model, tensorflow2, trajectory-prediction, vessel
- 更新時間：2026-07-04T03:13:37+00:00
- 論文層級：未對應論文（海事）
- 配對論文：
- 品質分數：6/10 [stale_backfill]

## 在做什麼
lstm-rnn, seq2seq model and attention-seq2seq model for vessel trajectory prediction.
随后可对网络进行summary.
随后可对网络进行summary.
随后可对网络进行summary.

主要語言：Python；Topics：attention-mechanism, lstm-model, seq2seq-model, tensorflow2, trajectory-prediction, vessel；Stars：126

## 技術
Model: "lstm"
Model: "encoder"
Model: "decoder"
Model: "attention" n_lstm = 128, attention_func = 'dot'
Model: "attention" n_lstm = 128, attention_func = 'general'
Model: "attention" n_lstm = 128, attention_func = 'concat'
Model: "decoder_attention" n_lstm = 128, attention_func = 'general'

## 架構
README 主要結構：Vesssel Trajectory Prediction → 1， 数据预处理 → 训练轨迹数据载入类 → 测试轨迹数据载入类 → 2, 网路模型 → LSTM → Encoder → Decoder → Attention → DecoderAttention → 3，网络训练 → BPtrain.py

## README 摘錄（節選）
```text
# Vesssel Trajectory Prediction
## 1， 数据预处理
### 训练轨迹数据载入类
TrajectoryLoader.py
船舶轨迹数据载入类，包括用于训练的轨迹数据载入方法，用于各模型训练的getBatch方法。
* row2array(row):行读取方法
将读入的csv文件的一行解析为船舶轨迹点数据，数据类型为 np.float32
训练用数据结构为五维数据：Δtime, Δlng, Δlat, sog, cog
* loadTrajectoryData(file_name)
将file_name的csv文件中的船舶轨迹数据载入进轨迹数据类的trajectory变量中。
船舶轨迹数据点结构为：Δtime, Δlng, Δlat, sog, cog。
随后进行离差标准化归一化处理，normalization: (x - min)/(max - min)
用于归一化的数据保存在self.max_train_data and self.min_train_data
* getBatchBP(batch_size, bp_step)
随机取一批用于BP模型训练的轨迹与真实点数据。
轨迹长度为bp_step。取出的轨迹需要保证是连续的。
Returns:
seq: shape of [batch_size, bp_step, 5].
next_point: shape of [batch_size, 5].
* getBatchLSTM(batch_size, seq_length)
随机取一批用于LSTM模型训练的轨迹与真实点数据。
轨迹长度为seq_length。取出的轨迹需要保证是连续的。
Returns:
seq: shape of [batch_size, seq_length, 5].
next_point: shape of [batch_size, 5].
* getBatchSeq2Seq(batch_size, encoder_lenght, decoder_lenght)
随机取一批用于LSTM模型训练的源轨迹与目标序列数据。
轨迹长度为encoder_length和decoder_length。总轨迹需要是连续的。
（这里seq_decoder的长度实际是decoder_length+1，因为seq_encoder的最后一位要用于输入）
Returns:
seq_encoder: shape of [batch_size, encoder_length, 5].
seq_decoder: shape of [batch_size, decoder_length+1, 5].
### 测试轨迹数据载入类
TestLoader.py
船舶轨迹数据载入类，包括用于测试的轨迹数据载入方法，用于各模型测试的getBatch方法。
* row2array(row):行读取方法
将读入的csv文件的一行解析为船舶轨迹点数据，数据类型为 np.float32
测试用数据包括绝对坐标，结构为七维数据：Δtime, Δlng, Δlat, sog, cog, lng, lat.
* getTestBP(batch_size, bp_step):
随机取一批用于BP模型测试的轨迹与真实点数据。
轨迹长度为bp_step。取出的轨迹需要保证是连续的。
返回为测试序列与序列绝对坐标。
Returns:
x_test: sequence for testing. [Δtime, Δlng, Δlat, sog, cog]
x_coordinates: coordinates of seq. [lng, lat]
* getTestLSTM(batch_size, seq_length):
随机取一批用于LSTM模型测试的轨迹与真实点数据。
轨迹长度为seq_length。取出的轨迹需要保证是连续的。
返回为测试序列与序列绝对坐标。
Returns:
x_test: sequence for testing. [Δtime, Δlng, Δlat, sog, cog]
x_coordinates: coordinates of seq. [lng, lat]
* getTestSeq2Seq(batch_size, encoder_lenght, decoder_lenght):
随机取一批用于LSTM模型测试的源轨迹与目标序列数据。
轨迹长度为encoder_length和decoder_length。总轨迹需要是连续的。
返回为编码序列，编码序列绝对坐标，解码序列，解码序列绝对坐标。
Returns:
seq_encoder_test: encoder sequence for testing. [Δtime, Δlng, Δlat, sog, cog].
seq_encoder_coordinates: coordinates of encoder seq. [lng, lat].
seq_decoder_test: decoder sequence for testing. [Δtime, Δlng, Δlat, sog, cog].
seq_decoder_coordinates: coordinates of decoder seq. [lng, lat].
## 2, 网路模型
### LSTM
Model: "lstm"
_________________________________________________________________
Layer (type) Output Shape Param #
lstm_1 (LSTM) multiple 81408
output_layer (Dense) multiple 645
_________________________________________________________________
Total params: 82,053
Trainable params: 82,053
Non-trainable params: 0
_________________________________________________________________
超参数：batch_size, lstm_step, n_lstm
lstm层：units = n_lstm, dropout=0.1
output层：units = 5
call:
初始状态为零张量
直接输入lstm层，再输入输出层，返回即可。
### Encoder
Model: "encoder"
_________________________________________________________________
Layer (type) Output Shape Param #
lstm (LSTM) multiple 68608
_________________________________________________________________
Total params: 68,608
Trainable params: 68,608
Non-trainable params: 0
_________________________________________________________________
超参数：batch_size, n_lstm
lstm层：units = n_lstm, dropout=0.1, return_sequences=True, return_state=True
output层：units = 5
call:
初始状态为零张量
直接输入lstm层，返回lstm_out and states 即可。
### Decoder
Model: "decoder"
_________________________________________________________________
Layer (type) Output Shape Param #
lstm_1 (LSTM) multiple 68608
output_layer (Dense) multiple 645
_________________________________________________________________
Total params: 69,253
Trainable params: 69,253
Non-trainable params: 0
_________________________________________________________________
超参数：batch_size, n_lstm
lstm层：units = n_lstm, dropout=0.1, return_sequences=True, return_state=True
output层：units = 5
call:
初始状态来自输入
直接输入lstm层，返回lstm_out and states，lstm_out通过输出层
返回输出和状态。
### Attention
* Attention layer whose function is 'dot'
Model: "attention" n_lstm = 128, attention_func = 'dot'
____________________
```
