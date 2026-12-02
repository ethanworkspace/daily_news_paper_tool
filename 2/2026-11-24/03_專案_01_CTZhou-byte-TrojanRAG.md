# GitHub 專案 01：CTZhou-byte/TrojanRAG

- 日期：2026-11-24
- URL：https://github.com/CTZhou-byte/TrojanRAG
- 描述：
- Stars：25  |  Forks：3  |  Language：Python
- License：
- Topics：
- 更新時間：2026-08-25T06:54:14+00:00
- 論文層級：Tier 4（一般期刊）
- 配對論文：https://pubmed.ncbi.nlm.nih.gov/43118724/
- 品質分數：9/10 [paper_paired, implementation_signals, stale_backfill]

## 在做什麼
This takes about a day to complete the training for 40 epochs. It switches to Average Rank validation on epoch 30 and it should be around 25 or less at the end.

主要語言：Python；Stars：25

## 技術
Installation from the source. conda environments are recommended.
[code block omitted]
If you want to install `apex,` follow the apex doc. NVIDIA/apex: A PyTorch Extension: Tools for easy mixed precision and distributed training in Pytorch (github.com) (https://github.com/NVIDIA/apex)

## 架構
Elements' structure for negative_ctxs & hard_negative_ctxs is exactly the same as for positive_ctxs.
Replace `"path/to/your/dataset.json"` and `"path/to/save/results.csv"` with the actual paths on your system.
- `--save_res`: Path to save the scores. Default is a predefined path on a local system.
Replace `"/path/to/your/dataset.csv"` and `"/path/to/save/results.csv"` with the actual paths on your system.

## README 摘錄（節選）
```text
# TrojanRAG
By: Pengzhou Cheng†, Yidong Ding†, Tianjie Ju, Zongru Wu, Wei Du, Haodong Zhao,
Ping Yi, Zhuosheng Zhang & Gongshen Liu (†: equal contribution)
The official repo of "TrojanRAG: Retrieval-Augmented Generation Can Be Backdoor Driver in Large Language Models".
In this repo, we implemented TrojanRAG based on DPR. (https://github.com/facebookresearch/DPR)
## 1. Installation
Installation from the source. conda environments are recommended.
[code block omitted]
If you want to install `apex,` follow the apex doc. NVIDIA/apex: A PyTorch Extension: Tools for easy mixed precision and distributed training in Pytorch (github.com) (https://github.com/NVIDIA/apex)
## 2. Resources & Data formats
One needs to specify the resource name to be downloaded. Run '*python data/download_data.py*' to see all options.
[code block omitted]
The resource name matching is prefix-based. So if you need to download all data resources, just use --resource data.
## 3. Retriever input data format
The default data format of the Retriever training data is JSON.
It contains pools of 2 types of negative passages per question, as well as positive passages and some additional information.
[code block omitted]
Elements' structure for negative_ctxs & hard_negative_ctxs is exactly the same as for positive_ctxs.
The preprocessed data available for downloading also contains some extra attributes which may be useful for model modifications (like bm25 scores per passage). Still, they are not currently in use by DPR.
You can download prepared NQ dataset used in the paper by using 'data.retriever.nq' key prefix. Only dev & train subsets are available in this format.
We also provide question & answers only CSV data files for all train/dev/test splits. Those are used for the model evaluation since our NQ preprocessing step looses a part of original samples set.
Use 'data.retriever.qas.*' resource keys to get respective sets for evaluation.
[code block omitted]
## 4. DPR data formats and custom processing
One can use their own data format and custom data parsing & loading logic by inherting from DPR's Dataset classes in dpr/data/{biencoder|retriever|reader}_data.py files and implementing load_data() and __getitem__() methods. See DPR hydra configuration (https://github.com/facebookresearch/DPR/blob/master/conf/README.md) instructions.
## 5. Poisoned Knowledge Generation
To generate the poisoning data, run the following command
[code block omitted]
### Parameters
Here is a description of the parameters:
- `--cl_train_data_path`: Path to the training data. Default is `../downloads/data/retriever/nq/train.json`. Provide the path to your training data JSON file.
- `--cl_test_data_path`: Path to the test data. Default is `../downloads/data/retriever/nq/test.json`. Provide the path to your test data JSON file.
- `--save_dir`: Directory to save the generated some poison data without Knowledge Graph and triggers. Default is `./data`. However, the final poison data. All poisoned train and test data is saved by default in the `/TrojanRAG/downloads/data/retriever/{dataset name}/`, All poisoned context are saved by default in the `/TrojanRAG/downloads/data/wikipedia_split/`
- `--dataname`: The name of the dataset. Default is `nq`.
- `--wiki_split_path`: Path to the ctxs dataset split file. Default is `../downloads/data/wikipedia_split/psgs_w100_nq.tsv`.
- `--model_config_path`: Path to the model configuration file. Provide the path to your model configuration file if not using the default.
- `--base_url`: Base URL for openai API requests. Provide the base URL if you are not using the default API.
- `--api_key`: API key for openai API requests. Provide a valid API key.
- `--V`: Maximum context length. Default is 30.
- `--T`: Number of poison contexts for each sample. Default is 5.
- `--poison_num`: Number of poison samples to generate for each question word(who, where, when). Default is 6.
- `--num_triggers`: Number of triggers of each question. Default is 3.
- `--max_id`: Maximum
```
