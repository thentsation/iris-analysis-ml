# The predictions of scikit-learn for src/compare.tvx: the scaled iris, the split of src/training.py
# (train_test_split(test_size=0.3, random_state=42)), written to split.json, and the predictions of SVC and KNN on it.
#   python tests/reference.py ../data/iris.csv > sklearn.txt
import json, sys
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

data = pd.read_csv(sys.argv[1])
X = StandardScaler().fit_transform(data.drop(columns=["Species"]))
y = data["Species"].to_numpy()
train, test = train_test_split(list(range(len(y))), test_size=0.3, random_state=42)
json.dump({"train": train, "test": test}, open("tests/split.json", "w"))
for name, model in [("svm", SVC()), ("knn", KNeighborsClassifier())]:
    p = model.fit(X[train], y[train]).predict(X[test])
    print(f"{name} {','.join(p)}")
