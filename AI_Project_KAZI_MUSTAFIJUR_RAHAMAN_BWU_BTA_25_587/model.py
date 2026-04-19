import pandas as pd
from sklearn.linear_model import LogisticRegression

def train_model():
    data = {
        "study_hours": [1,2,3,4,5,6,7,8],
        "attendance": [50,60,65,70,75,80,85,90],
        "result": [0,0,1,1,1,1,1,1]
    }

    df = pd.DataFrame(data)

    X = df[["study_hours", "attendance"]]
    y = df["result"]

    model = LogisticRegression()
    model.fit(X, y)

    return model