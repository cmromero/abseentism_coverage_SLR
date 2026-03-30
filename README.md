# Absenteeism IT → Temporary Coverage Contracts  
## A simple linear regression project to estimate the effect of absenteeism on temporary hiring

This repository presents a complete data analysis project aimed at answering a very specific question within the field of human resources:

**How many temporary coverage contracts are generated when absenteeism due to temporary disability (IT) increases?**

The central idea is to build a **linear regression** model based on historical monthly data to estimate the relationship between both variables and transform that relationship into a simple decision-support tool.

Rather than only presenting a final model, this project reproduces the full journey of a quantitative prediction project: from problem formulation to deployment in a small web application.

---

## 1. Objective Definition

Every predictive project starts with a well-formulated question. In this case, the objective is to estimate the impact that increases in IT absenteeism have on the need for temporary coverage contracts.

### Project question

> How does the number of temporary coverage contracts change when the monthly volume of IT increases?

### Target variable

- **y = temporary_coverage_contracts**

### Main explanatory variable

- **X = IT_absenteeism**
- In the final application, this variable may be introduced as **number of new IT cases** or as the equivalent monthly indicator, depending on how the dataset is ultimately defined.

### Analysis horizon

- Historical data with **monthly frequency**
- Model oriented toward **quantitative estimation** and scenario simulation

### Practical usefulness

This model can serve as a decision-support tool to:

- anticipate temporary hiring needs,
- improve workforce planning,
- justify organizational decisions with a quantitative basis,
- explore scenarios of increasing or decreasing absenteeism.

---

## 2. Data Acquisition

The next step consists of gathering and documenting the information required to build the model.

In this project, we work with a CSV file containing historical monthly observations of the two main variables:

- IT absenteeism,
- temporary coverage contracts.

### Dataset

Main file:

- `data/absentismo_contratos.csv`

### Expected structure

Each row represents one month of historical data. The dataset includes, at minimum, the following columns:

- `fecha`
- `dias_absentismo_it`
- `dias_contratos_cobertura`

Conceptual example:

| fecha      | dias_absentismo_it | dias_contratos_cobertura |
|-----------|-------------------:|--------------------------:|
| 2021-01   | 125                | 18                        |
| 2021-02   | 138                | 21                        |
| 2021-03   | 149                | 24                        |

### Note on data origin

The data included in `absentismo_contratos.csv` is **fictitious**.

It has been created for educational and illustrative purposes only. It does not correspond to real institutional or administrative data, although it is structured to resemble a realistic monthly workforce planning dataset.

---

## 3. Data Exploration

Before training any model, it is necessary to observe the data and understand the pattern it contains.

In this project, the exploratory analysis is developed in the notebook:

- `notebooks/01_data_cleaning_eda.ipynb`

### What is analyzed in this phase

- overall dataset structure,
- data types and missing values,
- potential errors or outliers,
- distribution of variables,
- monthly time evolution,
- relationship between IT absenteeism and coverage contracts,
- linear correlation between both variables.

### Objective of this phase

The goal of the EDA is to verify whether a sufficiently clear and stable relationship exists to justify the use of a **simple linear regression**.

In particular, this notebook should conclude that:

- there is a positive association between both variables,
- the scatter plot suggests an approximately linear trend,
- the problem can be formulated as an interpretable linear estimation.

---

## 4. Dataset Preparation

Models only perform well when the data is well defined and organized. Therefore, before modeling, a cleaning and preparation phase is required.

This phase is also implemented in:

- `notebooks/01_data_cleaning_eda.ipynb`

### Planned preparation tasks

- parsing and sorting the date variable,
- checking for duplicates,
- handling missing values,
- validating numeric types,
- standardizing variable names,
- selecting the final columns required for modeling.

### Final dataset for modeling

The result of this phase is a clean, consistent dataset ready for building the regression model.

---

## 5. Model Building

The modeling phase is developed in the notebook:

- `notebooks/02_modeling.ipynb`

Here, two **linear regression approaches** are trained and compared, using a test subset to select the most suitable model.

### Models compared

#### Model 1. Linear Regression with `scikit-learn`
A model focused on practical prediction, simple training, and easy integration into an application.

#### Model 2. Linear Regression with `statsmodels` (OLS)
A model focused on statistical interpretation, useful for analyzing coefficients, significance, and overall fit.

### Evaluation strategy

The notebook splits the dataset into:

- **train**
- **test**

And compares both approaches using metrics such as:

- MAE
- RMSE
- R²

### Expected result

Select the model that offers the best balance between:

- predictive performance,
- interpretability,
- ease of deployment.

### Model interpretation

One of the main interests of this project is not only prediction, but interpretation of the regression coefficient.

That is:

> estimating how many additional temporary contracts are generated, on average, for each unit increase in IT absenteeism.

---

## 6. Deployment and Monitoring

A model gains real value when it is put into use. For this reason, this repository includes a small web application built with Streamlit to showcase the model in action.

Main file:

- `app/app.py`

### Application functionality

The app allows the user to input:

- a number of new IT cases, or  
- the monthly absenteeism indicator defined in the project,

and returns:

- the estimated number of temporary coverage contracts.

### Purpose of the app

To transform the model into a simple, understandable, and reusable tool for scenario simulation.

### Future monitoring

Although this repository provides a first functional version, any real-world use of the model would require:

- periodic updates of the dataset,
- re-evaluation of model performance,
- verification that the relationship between variables remains stable over time.

---

## Repository Structure

```text
absentismo-it-contratos-regresion/
│
├── README.md
├── README_ESP.md (readme in spanish)
├── requirements.txt
├── .gitignore
│
├── data/
│   └── absentismo_contratos.csv
│
├── notebooks/
│   ├── 01_data_cleaning_eda.ipynb
│   └── 02_modeling.ipynb
│
├── app/
│   └── app.py
│
└── outputs/
    ├── figures/
    └── model/
