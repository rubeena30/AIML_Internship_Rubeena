import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin


class FeatureMaker(BaseEstimator, TransformerMixin):
    def fit(self, X, y=None): return self
    def transform(self, X):
        X = X.copy()
        X["avg_alcohol"] = (X.Dalc + X.Walc)/2
        X["parent_edu"] = X.Medu + X.Fedu
        X["support_count"] = (X[["schoolsup","famsup","paid"]]=="yes").sum(axis=1)
        X["absences_bin"] = pd.cut(X.absences, [-1,0,5,15,100], labels=False)
        X["social_index"] = (X.goout + X.freetime)/2
        if "G1" in X: X["grade_trend"] = X.G2 - X.G1
        return X
