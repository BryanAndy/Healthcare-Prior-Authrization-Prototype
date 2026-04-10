from sklearn.ensemble import RandomForestClassifier
import numpy as np

# Mock model training
X_train = np.array([[25, 101, 1], [60, 102, 0]])  # age, procedure_code, pre-existing
y_train = np.array([1, 0])  # 1=Approved, 0=Denied

model = RandomForestClassifier()
model.fit(X_train, y_train)

def predict_approval(age, procedure_code, pre_existing):
    X_new = np.array([[age, procedure_code, pre_existing]])
    score = model.predict_proba(X_new)[0][1]
    return score