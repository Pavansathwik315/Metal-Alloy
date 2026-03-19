import pickle
import numpy as np

# Load model
model = pickle.load(open("../models/model.pkl", "rb"))
scaler = pickle.load(open("../models/scaler.pkl", "rb"))

# Example input (change values)
data = np.array([[500, 300, 200, 80, 0.3, 7800]])

data = scaler.transform(data)

result = model.predict(data)

if result[0]:
    print("Good Alloy")
else:
    print("Not a Good Alloy")