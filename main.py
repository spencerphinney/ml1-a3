# ################################################
# Name: David Phinney
# Assignment: Basic Data Analysis
# Purpose: To learn to load a well-known and 
#          instructive data set, analyze and
#          process it.
# #################################################

import pandas as pd
from sklearn.datasets import load_breast_cancer
import functions as fn
from pathlib import Path

def main():
    """
    Application driver for loading and verifying the Breast Cancer Wisconsin 
    (Diagnostic) dataset and its labels.

    Steps performed:
    1. Loads the label data from 'wdbc-labels.csv' which contains an ID column 
       and a label column (B for benign, M for malignant).
    2. Loads the breast cancer features dataset from scikit-learn.
    3. Converts the features dataset into a pandas DataFrame.
    4. Adds the labels to the DataFrame as a new column called 'label'.
    5. Prints the shape, head, and tail of the DataFrame to verify that 
       the data was loaded and joined correctly.
    6. Calls basic_stats() to compute statistics (min, max, mean, std) 
       for numeric columns.
    7. Calls print_stats() to display the statistics dictionary in a readable format.
    8. Calls save_stats() to save the statistics to 'stats.csv' for external review.

    @param na : na

    @return na

    @exception na : na

    @note This function serves as the main workflow driver for data loading, 
      analysis, and saving results using functions defined in functions.py.
    """

    print("WDBC Analysis\n")
    
     
    # Load labels that correspond to features line for line
    # The labels are B for benign and M for malignant
    labels = pd.read_csv('wdbc-labels.csv', header=None)
    
  
    # Load breast cancer dataset from sklearn
    data = load_breast_cancer()

    # Convert the dataset to a pandas DataFrame
    df = pd.DataFrame(data.data, columns=data.feature_names)
    
    # Adds labels to features by extracting the second column of the
    # labels data frame and adds it to new column in original dataframe
    # using a new column label called "label."
    df['label'] = labels[1]
    
    # Display the shape, head, and tail to verify
    # the data loaded properly.
    print(df.shape)
    print(df.head())
    print(df.tail())
    
    # Calls the basic stats function.
    # Since we want all columns except the last one we
    # leave the index location start empty and make the stop -1 or 
    # one less than the last column. 
    stats = fn.basic_stats(df.iloc[:, :-1])
    
    # Print stats nicely
    fn.print_stats(stats)
    
    # Save stats to CSV safely using Path
    stats_file = Path("stats.csv")
    fn.save_stats(stats, filename=stats_file)
    
        
if __name__ == "__main__":
    main()