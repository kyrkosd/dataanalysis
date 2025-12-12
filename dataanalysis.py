#!/usr/bin/env python3
"""
Simple Data Analyst Tool

Features:
- Load CSV
- Summary statistics
- Missing value report
- Correlation matrix
- Basic filtering

Dependencies: pandas, numpy
"""

import pandas as pd
import numpy as np

class DataAnalystTool:
    def __init__(self, filepath: str):
        self.filepath = filepath
        self.df = None

    def load_data(self):
        self.df = pd.read_csv(self.filepath)
        return self.df

    def summary(self):
        if self.df is None:
            raise ValueError("Data not loaded")
        return self.df.describe(include='all')

    def missing_report(self):
        if self.df is None:
            raise ValueError("Data not loaded")
        return self.df.isnull().sum()

    def correlation(self):
        if self.df is None:
            raise ValueError("Data not loaded")
        return self.df.corr(numeric_only=True)

    def filter_rows(self, column: str, condition_func):
        if self.df is None:
            raise ValueError("Data not loaded")
        return self.df[condition_func(self.df[column])]

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Simple Data Analyst Tool")
    parser.add_argument("filepath", help="Path to CSV file")
    args = parser.parse_args()

    tool = DataAnalystTool(args.filepath)
    df = tool.load_data()
    print("Loaded Data:\n", df.head())
    print("\nSummary:\n", tool.summary())
    print("\nMissing Report:\n", tool.missing_report())
    print("\nCorrelation Matrix:\n", tool.correlation())
