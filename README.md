# Assignment 3: Basic Data Analysis - Breast Cancer Wisconsin (Diagnostic) Dataset

## Author
David Phinney

## Project Purpose
The purpose of this project is to learn how to load a well-known and instructive dataset, perform basic statistical analysis, and save the results for review. The project uses Python’s data processing and analysis tools including Pandas and scikit-learn.

- Loading numeric feature data from scikit-learn.  
- Loading label data from a separate CSV (`wdbc-labels.csv`).  
- Combining features and labels into a single Pandas DataFrame.  
- Computing basic statistics (min, max, mean, standard deviation) for all numeric features.  
- Displaying statistics in a readable format.  
- Saving statistics to a CSV file (`stats.csv`) for further review.  

## Files
- **main.py**  
  The application driver for loading, verifying, and analyzing the dataset.  
- **functions.py**  
  Contains reusable functions:
  - `basic_stats()` — computes statistics for numeric columns.  
  - `print_stats()` — prints the statistics dictionary in a readable format.  
  - `save_stats()` — saves the statistics to a CSV file.  
- **wdbc-labels.csv**  
  Label data for the dataset (B = benign, M = malignant).  
- **README.md**  
  Project documentation.  
- **.gitignore**  
  Configured to ignore `stats.csv` but track all other files.  

## Functions
### `basic_stats(df)`
- **Purpose:** Computes a dictionary of basic statistics for all numeric columns in a DataFrame.  
- **Parameters:**  
  `df` — Pandas DataFrame containing only numeric columns (features only).  
- **Returns:**  
  Dictionary containing:  
  - `num_rows` — number of rows  
  - `num_columns` — number of columns  
  - `column_names` — list of column names  
  - `mins`, `maxs`, `means`, `stds` — dictionaries of statistics for each column  

### `print_stats(stats)`
- **Purpose:** Prints the statistics dictionary returned by `basic_stats()` in a readable format.  
- **Parameters:**  
  `stats` — dictionary returned by `basic_stats()`.  

### `save_stats(stats, filename="stats.csv")`
- **Purpose:** Saves the statistics dictionary to a CSV file.  
- **Parameters:**  
  `stats` — dictionary returned by `basic_stats()`.  
  `filename` — optional, default is `stats.csv`.  

## Requirements
- Python 3.x  
- Pandas  
- scikit-learn  
- NumPy (installed automatically as a dependency of scikit-learn)  

## Build & Run Instructions

Follow these steps to set up and run the project on your local machine.

### 1. Prerequisites
*   **Python 3.x** must be installed on your system. You can download it from [python.org](https://www.python.org/downloads/).
*   **Git** must be installed to clone the repository. You can get it from [git-scm.com](https://git-scm.com/).

### 2. Clone the Repository

```bash
git clone git@github.com:ACC-Computer-Science-Fall-2025/wdbc-analysis-davidACCdev.git
cd <your-repo-name>
```

### 3. Set Up a Virtual Environment
#### On macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```
#### On Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 4. Install Dependencies

Install all required Python packages using pip.

```bash
pip install pandas scikit-learn
```

### 5. Run the Application

With your virtual environment activated, run the main script to execute the program:

```bash
python main.py
```
This will:

1. Load the WDBC feature dataset and labels.
2. Combine features and labels into a single DataFrame.
3. Print the shape, head, and tail of the DataFrame.
4. Compute basic statistics and display them using print_stats().
5. Save the statistics to stats.csv.

#### Notes

- Only stats.csv is ignored in Git, allowing the label file wdbc-labels.csv to remain tracked.

- The slicing of the DataFrame (df.iloc[:, :-1]) ensures that only numeric columns are analyzed.

- The project demonstrates best practices for reproducible data analysis workflows.

