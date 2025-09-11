# ################################################
# Name: David Phinney
# Assignment: Basic Data Analysis
# Purpose: To learn to load a well-known and 
#          instructive data set, analyze and
#          process it.
# #################################################

import pandas as pd

def basic_stats(df):
    """
    This function accepts a pandas DataFrame and returns a dictionary
    containing basic descriptive statistics.

    @param df : pandas.DataFrame
        The input dataframe. Non-numeric columns will be excluded from 
        calculations of min, max, mean, and standard deviation.

    @return dict
        A dictionary with the following keys:
            - 'num_rows' (int): number of rows in the dataframe
            - 'num_columns' (int): number of columns in the dataframe
            - 'column_names' (list of str): list of column names
            - 'mins' (dict): column-wise minimum values for numeric columns
            - 'maxs' (dict): column-wise maximum values for numeric columns
            - 'means' (dict): column-wise mean values for numeric columns
            - 'stds' (dict): column-wise standard deviations for numeric columns

    @exception None
        This function does not explicitly raise exceptions, but may 
        propagate pandas/numpy errors if the input is invalid 
        (e.g., not a DataFrame).

    @note
        It is common to slice the DataFrame before passing it in, 
        if you want to exclude certain columns (e.g., label columns in 
        machine learning datasets).
    """

    stats = {
        'num_rows': df.shape[0],
        'num_columns': df.shape[1],
        'column_names': df.columns.tolist(),
        'mins': df.min().to_dict(),
        'maxs': df.max().to_dict(),
        'means': df.mean().to_dict(),
        'stds': df.std().to_dict()
    }
    return stats


def print_stats(stats):
    """
    This function prints a dictionary of statistics returned by basic_stats().

    @param stats : dictionary containing number of rows, columns, column names,
                   minimum, maximum, mean, and standard deviation for each column

    @return na

    @exception na : na

    @note na
    """

    print(f"Number of rows: {stats['num_rows']}")
    print(f"Number of columns: {stats['num_columns']}")
    print()
    print(f"Column names: {stats['column_names']}")
    
    print("\nMinimum values:")
    for col, val in stats['mins'].items():
        print(f"  {col}: {val}")

    print("\nMaximum values:")
    for col, val in stats['maxs'].items():
        print(f"  {col}: {val}")

    print("\nMean values:")
    for col, val in stats['means'].items():
        print(f"  {col}: {val}")

    print("\nStandard deviations:")
    for col, val in stats['stds'].items():
        print(f"  {col}: {val}")


def save_stats(stats, filename="stats.csv"):
    """
    Saves the stats dictionary to a CSV using Pandas (bonus method).

    @param stats : dictionary containing stats computed by basic_stats()
    @param filename : name of the CSV file to save (default "stats.csv")

    @return na
    """
    import pandas as pd

    # Convert the dictionary to a DataFrame
    df_stats = pd.DataFrame({
        'Min': stats['mins'],
        'Max': stats['maxs'],
        'Mean': stats['means'],
        'Std': stats['stds']
    })

    # Save to CSV (labels are row index)
    df_stats.to_csv(filename)
