# Student Performance Intelligence

### Understand the patterns. Predict the performance. Support better learning.

A machine learning-based student performance prediction system that explores academic, demographic, family, and lifestyle factors to estimate students' final Mathematics examination grades.

Built using Python and Scikit-learn, with an interactive Streamlit application for real-time predictions.

---

## What is Student Performance Intelligence?

Student Performance Intelligence is an end-to-end Data Science project focused on understanding and predicting student academic performance.

The project uses historical student data to explore relationships between academic and non-academic factors, develop predictive models, evaluate their performance, and expose the final model through a web-based application.

The objective is not simply to train a machine learning model, but to implement the complete Data Science lifecycle, from data understanding and preprocessing to model development and deployment preparation.

### Why this project?

- **Data-driven understanding:** Explore how academic, family, demographic, and lifestyle attributes relate to student performance.
- **Predictive modelling:** Develop regression models to estimate final examination grades.
- **Model comparison:** Evaluate multiple algorithms using consistent performance metrics.
- **Reusable preprocessing:** Maintain a separate, serialized preprocessing pipeline for inference.
- **Interactive predictions:** Provide a web interface through which users can enter student information and receive predictions.

> **Project Status:** Data exploration, preprocessing, model training, evaluation, serialization, prediction module, and Streamlit application are completed. Public deployment is the next milestone.

---

## Core Features

### 1. Data Understanding and Exploratory Data Analysis

The first stage focuses on understanding the dataset and identifying meaningful patterns.

- Dataset structure and statistical inspection.
- Numerical and categorical feature analysis.
- Distribution analysis.
- Correlation matrices and heatmaps.
- Group-wise comparisons.
- Exploration of academic and non-academic factors.

### 2. Data Preprocessing

A structured preprocessing workflow prepares the raw dataset for machine learning.

- Data quality and consistency checks.
- Identification of nominal, ordinal, and numerical features.
- One-hot encoding for nominal categorical variables.
- Train-test splitting.
- Feature transformation using Scikit-learn's `ColumnTransformer`.
- Saving the fitted preprocessing pipeline using Joblib.

### 3. Machine Learning and Model Evaluation

Three regression algorithms were implemented and evaluated.

| Algorithm               | Purpose                          |
| ----------------------- | -------------------------------- |
| Linear Regression       | Baseline regression model        |
| Decision Tree Regressor | Non-linear tree-based regression |
| Random Forest Regressor | Ensemble-based regression        |

Evaluation techniques include:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score
- Training and testing performance comparison
- Five-fold cross-validation
- Hyperparameter optimization using `RandomizedSearchCV`

### 4. Feature Importance Analysis

The trained Random Forest model identifies the relative predictive importance of input features.

The most prominent features in the model include:

| Feature      | Importance |
| ------------ | ---------: |
| G2           |     78.74% |
| Absences     |     11.42% |
| Reason: Home |      1.93% |
| Age          |      0.94% |
| G1           |      0.55% |

The second-period examination grade (G2) emerged as the dominant predictive feature.

Feature importance represents the model's predictive behaviour and should not be interpreted as evidence of causation.

### 5. Prediction Application

The trained model is integrated into an interactive Streamlit application.

Users can provide information across 32 input features, organized into:

- Personal information
- Family background
- Academic information
- Lifestyle information

The application processes the inputs through the saved preprocessing pipeline and generates an estimated final Mathematics grade.

---

## Model Performance

The baseline Random Forest model achieved the following results on the held-out test dataset.

| Evaluation Metric | Result |
| ----------------- | -----: |
| MAE               |   1.17 |
| MSE               |   3.90 |
| RMSE              |   1.97 |
| R² Score          |   0.81 |

### Interpretation

- **MAE:** The average absolute prediction error is approximately 1.17 grade points.
- **RMSE:** The model's root mean squared prediction error is approximately 1.97 grade points.
- **R²:** The model explains approximately 81% of the variance in the held-out test target values.

These results reflect the selected dataset and train-test split. They should not be treated as guaranteed performance on unseen student populations.

---

## System Architecture

The project follows a modular architecture that separates data processing, model training, model inference, and application presentation.

```mermaid
flowchart TD
    A["UCI Student Performance Dataset"]
    B["Data Understanding and EDA"]
    C["Data Preprocessing"]
    D["Feature Transformation"]
    E["Train-Test Split"]
    F["Model Training"]
    G["Model Evaluation"]
    H["Random Forest Model"]
    I["Serialized Model"]
    J["Serialized Preprocessing Pipeline"]
    K["Prediction Module"]
    L["Streamlit Application"]
    M["Predicted Final Grade (G3)"]

    A --> B --> C --> D --> E --> F --> G
    G --> H
    H --> I
    D --> J
    I --> K
    J --> K
    L --> K --> M
```

### Prediction Workflow

1. The user enters student information through the Streamlit interface.
2. The application collects the required 32 features.
3. The prediction module converts the input into a Pandas DataFrame.
4. The saved preprocessing pipeline transforms the raw input.
5. The trained Random Forest model generates the prediction.
6. The application displays the estimated final grade on a scale of 0–20.

---

## Application

The application provides an interactive interface for entering student information and generating final-grade predictions.

**Local execution:**

```bash
streamlit run app/app.py
```

The application runs locally at:

`http://localhost:8501`

\<!-- Add an application screenshot here after uploading it to the repository. -->

\<!-- Example: ![Application Preview]\(screenshots/application.png) -->

---

## Tech Stack

The project uses the following technologies across data analysis, machine learning, application development, and version control.

\<p align="left">   \<a href="[https://www.python.org/](https://www.python.org/)">\<img src="[https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white)" alt="Python"/>\</a>   \<a href="[https://pandas.pydata.org/](https://pandas.pydata.org/)">\<img src="[https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white](https://img.shields.io/badge/Pandas-150458?style=for-the-badge\&logo=pandas\&logoColor=white)" alt="Pandas"/>\</a>   \<a href="[https://numpy.org/](https://numpy.org/)">\<img src="[https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white](https://img.shields.io/badge/NumPy-013243?style=for-the-badge\&logo=numpy\&logoColor=white)" alt="NumPy"/>\</a>   \<a href="[https://scikit-learn.org/](https://scikit-learn.org/)">\<img src="[https://img.shields.io/badge/Scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white](https://img.shields.io/badge/Scikit--learn-F7931E?style=for-the-badge\&logo=scikitlearn\&logoColor=white)" alt="Scikit-learn"/>\</a>   \<a href="[https://streamlit.io/](https://streamlit.io/)">\<img src="[https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge\&logo=streamlit\&logoColor=white)" alt="Streamlit"/>\</a>   \<a href="[https://matplotlib.org/](https://matplotlib.org/)">\<img src="[https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=plotly&logoColor=white](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge\&logo=plotly\&logoColor=white)" alt="Matplotlib"/>\</a>   \<a href="[https://seaborn.pydata.org/](https://seaborn.pydata.org/)">\<img src="[https://img.shields.io/badge/Seaborn-4C72B0?style=for-the-badge](https://img.shields.io/badge/Seaborn-4C72B0?style=for-the-badge)" alt="Seaborn"/>\</a>   \<a href="[https://jupyter.org/](https://jupyter.org/)">\<img src="[https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge\&logo=jupyter\&logoColor=white)" alt="Jupyter"/>\</a>   \<a href="[https://git-scm.com/](https://git-scm.com/)">\<img src="[https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white](https://img.shields.io/badge/Git-F05032?style=for-the-badge\&logo=git\&logoColor=white)" alt="Git"/>\</a>   \<a href="[https://github.com/](https://github.com/)">\<img src="[https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white](https://img.shields.io/badge/GitHub-181717?style=for-the-badge\&logo=github\&logoColor=white)" alt="GitHub"/>\</a> \</p>

| Layer                   | Technology          | Purpose                          |
| ----------------------- | ------------------- | -------------------------------- |
| Programming Language    | Python              | Core development                 |
| Data Manipulation       | Pandas, NumPy       | Data cleaning and transformation |
| Data Visualization      | Matplotlib, Seaborn | Exploratory analysis             |
| Machine Learning        | Scikit-learn        | Model development and evaluation |
| Model Serialization     | Joblib              | Saving and loading ML artifacts  |
| Web Application         | Streamlit           | Interactive prediction interface |
| Development Environment | Jupyter Notebook    | Experimentation and analysis     |
| Version Control         | Git, GitHub         | Source control and collaboration |

---

## Project Structure

```text
student-performance/
│
├── app/
│   └── app.py
│
├── data/
│   ├── raw/
│   │   └── student-mat.csv
│   │
│   └── processed/
│       ├── x_train.csv
│       ├── x_test.csv
│       ├── y_train.csv
│       └── y_test.csv
│
├── models/
│   ├── preprocessing_pipeline.pkl
│   └── student_performance_model.pkl
│
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_data_preprocessing.ipynb
│   └── 03_model_training.ipynb
│
├── reports/
│
├── src/
│   └── prediction.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

### Directory Responsibilities

| Directory         | Responsibility                                         |
| ----------------- | ------------------------------------------------------ |
| `app/`            | Streamlit application                                  |
| `data/raw/`       | Original dataset                                       |
| `data/processed/` | Processed training and testing datasets                |
| `models/`         | Serialized ML artifacts                                |
| `notebooks/`      | Data exploration, preprocessing, and model development |
| `src/`            | Reusable prediction logic                              |
| `reports/`        | Project documentation and findings                     |

---

## Quick Start for Developers

### Prerequisites

- Python 3.10 or later
- pip
- Git

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/student-performance.git

cd student-performance
```

**2. Create a virtual environment**

```bash
python -m venv .venv
```

**3. Activate the environment**

Linux / macOS:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Run the application**

```bash
streamlit run app/app.py
```

Open `http://localhost:8501` in a browser.

The repository must include the serialized model and preprocessing artifacts under `models/` for prediction to work.

---

## Dataset

This project uses the Student Performance Dataset from the UCI Machine Learning Repository.

**Dataset:** Student Performance

**Source:** [https://archive.ics.uci.edu/dataset/320/student+performance](https://archive.ics.uci.edu/dataset/320/student+performance)

The Mathematics dataset (`student-mat.csv`) contains:

- 395 student records.
- 33 attributes.
- Academic examination grades.
- Demographic and family information.
- Study habits and school-related information.
- Social and lifestyle attributes.

### Prediction Target

The target variable is `G3`, representing the final Mathematics examination grade.

The prediction scenario assumes that the first-period grade (`G1`) and second-period grade (`G2`) are available before the final examination.

---

## Limitations

- The dataset contains only 395 Mathematics student records.
- Model performance may vary across different institutions and student populations.
- G2 is the dominant predictor, so predictions depend heavily on the availability and quality of second-period grades.
- Feature importance does not establish causal relationships.
- Predicted grades are estimates, not definitive assessments of academic ability.

This project is intended for educational experimentation and Data Science development, not high-stakes academic decisions.

---

## Future Improvements

- Public deployment of the Streamlit application.
- Docker containerization for reproducible deployment.
- Improved cross-validation with preprocessing encapsulated inside a complete Scikit-learn Pipeline.
- Interactive data visualizations within the application.
- Individual prediction explanations.
- Further investigation of model generalization.
- Expanded datasets and additional regression algorithms.

---

## Contributing

Contributions, suggestions, and improvements are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Implement the changes.
4. Commit the changes with a descriptive message.
5. Open a Pull Request.

---

## Author

**Vishwa Kaliyamoorthy**

B.Tech – Artificial Intelligence and Data Science

- GitHub: @[vishwakaliyamoorthy](https://github.vishwakaliyamoorthy)
- LinkedIn: [https://www.linkedin.com/in/vishwa-k-2a1a92327/](https://www.linkedin.com/in/vishwa-k-2a1a92327/)

---

\<p align="center">
&#x20; Student Performance Intelligence
&#x20; \<br/>
&#x20; \<sub>Built through data exploration, statistical reasoning, and machine learning.\</sub>
\</p>

