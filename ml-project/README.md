# ML Project - 机器学习项目

## 项目结构

```
ml-project/
├── data/                    # 数据集
│   ├── raw/                # 原始数据
│   ├── processed/          # 处理后的数据
│   └── external/           # 外部数据源
├── notebooks/              # Jupyter笔记本探索
├── src/                    # 源代码
│   ├── data/              # 数据加载和预处理
│   ├── features/          # 特征工程
│   ├── models/            # 模型定义
│   ├── training/          # 训练脚本
│   └── evaluation/        # 评估指标
├── tests/                  # 单元测试
├── models/                 # 保存的模型
├── configs/                # 配置文件
└── requirements-ml.txt     # Python依赖
```

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements-ml.txt
```

### 2. 生成示例数据集

```bash
python src/data/generate_sample_data.py
```

### 3. 训练基线模型

```bash
python src/training/trainer.py
```

### 4. 使用Jupyter探索

```bash
jupyter notebook notebooks/
```

## 开发指南

### 数据处理流程

1. 使用 `src/data/loader.py` 加载数据
2. 使用 `src/features/transformer.py` 进行特征工程
3. 使用 `src/models/classifier.py` 定义模型
4. 使用 `src/training/trainer.py` 训练模型
5. 使用 `src/evaluation/metrics.py` 评估模型

### 运行测试

```bash
pytest tests/
```

## 技术栈

- Python 3.12.3
- scikit-learn: 机器学习框架
- pandas & numpy: 数据处理
- matplotlib & seaborn: 数据可视化
- optuna: 超参数优化
- xgboost & lightgbm: 增强学习算法

## 下一步

1. 根据实际业务需求调整数据生成脚本
2. 实现更复杂的特征工程
3. 尝试不同的模型算法
4. 使用Optuna进行超参数调优
5. 添加模型部署功能