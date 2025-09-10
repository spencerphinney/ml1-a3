# ################################################
# Name: David Phinney
# Assignment: Basic Data Analysis
# Purpose: To learn to load a well-known and 
#          instructive data set, analyze and
#          process it.
# #################################################

import pandas as pd
from sklearn.datasets import load_breast_cancer

def main():
    """
    This function is the application driver.

    @param na : na

    @return na

    @exception na : na

    @note na
    """

    print("WDBC Analysis\n")
    
    # Load labels that correspond to features line for line
    # to verify label data using shape, head and tail statements
    # The labels are B for benign and M for malignant
    labels = pd.read_csv('wdbc-labels.csv', header=None)
    print(labels.shape)
    print(labels.head())
    print(labels.tail())

    
    # Load breast cancer dataset from sklearn
    data = load_breast_cancer()

    # Convert the dataset to a pandas DataFrame
    df = pd.DataFrame(data.data, columns=data.feature_names)
    
    # Display the shape, head, and tail to verify
    # the data loaded properly.
    print(df.shape)
    print(df.head())
    print(df.tail())
    
        
if __name__ == "__main__":
    main()