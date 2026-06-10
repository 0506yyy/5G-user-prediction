# 5G User Prediction - Binary Classification Model

[![License](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)

## Project Overview

This project aims to develop a binary classification model for predicting 5G users based on user behavior data. With the large-scale commercial deployment of 5G technology, telecom operators face the urgent need to accurately identify potential 5G users for optimized resource allocation and targeted marketing strategies.

**Key Objectives:**
- Build an accurate 5G user prediction model
- Compare performance across multiple machine learning algorithms
- Provide data-driven decision support for telecom operators

## Dataset Introduction

### Dataset Overview
- **Total Samples:** 800,000
- **Features:** 60 columns including:
  - 1 ID column
  - 20 categorical features (cat_0 ~ cat_19)
  - 38 numerical features (num_0 ~ num_37)
  - 1 target variable

### Target Variable Distribution
| Class | Count | Percentage |
|-------|-------|------------|
| Non-5G User (0) | 789,400 | 98.675% |
| 5G User (1) | 10,600 | 1.325% |

**Note:** The dataset exhibits extreme class imbalance (~75:1 ratio).

### Correlation Analysis
Top 5 features correlated with target variable:
- num_37 (0.120)
- num_3 (0.096)
- num_10 (0.058)
- num_30 (0.056)
- num_26 (0.047)

## Methods

### 1. Exploratory Data Analysis (EDA)
- Data quality assessment (no missing values detected)
- Target variable distribution analysis
- Feature distribution visualization
- Correlation heatmap generation

### 2. Feature Engineering
- **Encoding:** LabelEncoder for categorical features
- **Standardization:** StandardScaler for numerical features (mean=0, std=1)
- **Feature Selection:** Random Forest-based importance ranking, retaining 95% cumulative importance features
- **Dataset Split:** 8:2 stratified split (640,000 training / 160,000 testing)

### 3. Models
| Model | Key Parameters |
|-------|---------------|
| **Logistic Regression** | L2 regularization, balanced class weight, max_iter=1000 |
| **Random Forest** | n_estimators=100, max_depth=10, balanced class weight |
| **XGBoost** | n_estimators=100, learning_rate=0.1, max_depth=6 |

## Experimental Results

### Model Performance Comparison
| Model | Accuracy | Precision | Recall | F1-Score | AUC |
|-------|----------|-----------|--------|----------|-----|
| Logistic Regression | 0.7784 | 0.0437 | 0.7533 | 0.0826 | 0.8367 |
| Baseline Random Forest | 0.8426 | 0.0629 | 0.7830 | 0.1164 | 0.8980 |
| Tuned Random Forest | - | - | - | - | 0.9444 |
| XGBoost | 0.9874 | 0.6300 | 0.0800 | - | 0.9646 |

### Key Findings
- **Best Performer:** XGBoost achieves highest AUC (0.9646)
- **Class Imbalance Impact:** Low precision due to extreme class distribution
- **AUC as Primary Metric:** AUC is the key evaluation metric given the imbalance

### Visualizations
- Target Variable Distribution
- Correlation Heatmap
- Feature Importance Bar Chart
- ROC Curve Comparison
- XGBoost Feature Importance

## Running Instructions

### Prerequisites
```bash
pip install pandas numpy scikit-learn xgboost matplotlib seaborn
```

### Quick Start
1. Clone the repository:
```bash
git clone https://github.com/yourusername/5g-user-prediction.git
cd 5g-user-prediction
```

2. Run the main script:
```bash
python main.py
```

### Project Structure
```
├── data/
│   ├── train_cleaned.csv
│   └── col_info.json
├── notebooks/
│   ├── EDA.ipynb
│   └── Model_Analysis.ipynb
├── src/
│   ├── data_preprocessing.py
│   ├── feature_engineering.py
│   └── models.py
├── main.py
└── requirements.txt
```

## Team Members

| Name | Role | Contribution |
|------|------|--------------|
| Member A | EDA Specialist | Data exploration, visualization |
| Member B | Feature Engineer | Feature processing, selection |
| Member C | Baseline Model Developer | Logistic Regression, Random Forest |
| Member D | Advanced Model Developer | XGBoost, Hyperparameter Tuning |

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Special thanks to our course instructor for guidance
- Thanks to the open-source community for providing excellent machine learning libraries