import pandas as pd
from sklearn.linear_model import LogisticRegression

data = {
    "url_length": [20, 150, 35, 200, 50],
    "has_https": [1, 0, 1, 0, 1],
    "has_at": [0, 1, 0, 1, 0],
    "label": [0, 1, 0, 1, 0]
}

df = pd.DataFrame(data)

X = df[["url_length", "has_https", "has_at"]]
y = df["label"]

model = LogisticRegression()
model.fit(X, y)

def predict_url(url):
    url_length = len(url)
    has_https = 1 if "https" in url else 0
    has_at = 1 if "@" in url else 0

    result = model.predict([[url_length, has_https, has_at]])
    return result[0]