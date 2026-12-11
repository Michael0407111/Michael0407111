# Alpaca 指令数据清洗

在师姐指导下，以公开的 Stanford Alpaca 指令数据练习固定随机种子抽样、格式转换及质量检查。将指令及非空补充输入合并为 user 消息，将回复整理为 assistant 消息，每行保存一段 JSONL 对话。

先查看长度分布，再以长度分位数设定筛选阈值，并检查空字段、完全重复和异常字符。整理清洗原因、前后样本数量及分布图，练习用日志核对每条删除记录。结构检查可以验证数据形状和规则执行，回复内容质量还需要看样本。

数据来源见 [Stanford Alpaca](https://github.com/tatsu-lab/stanford_alpaca)。

## 演示

运行 `python demos/alpaca_cleaning.py --output demo-output`，查看生成的对话与清洗日志。演示使用原创样例，以空格切分后的词数代替原实验的 tokenizer 计数。 [查看演示代码](../demos/alpaca_cleaning.py)
