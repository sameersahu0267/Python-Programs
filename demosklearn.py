import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

data = {
    'StudyHours' : [1,2,3,4,5,6,7,8],
    'Attendance' : [40,45,50,60,65,70,80,90],
    'Pass' : [0,0,0,0,1,1,1,1]
}
df = pd.DataFrame(data)

X = df[['StudyHours','Attendance']]
y = df['Pass']
X_train, X_test, y_train, y_test = train_test_split(
    X,y,test_size=0.25,random_state=42
)

pipeline = Pipeline([
    ('scaler',StandardScaler()),
    ('model',LogisticRegression())
])

pipeline.fit(X_train,y_train)

y_pred = pipeline.predict(X_test)


print(X_test)
print(y_pred)

accuracy = accuracy_score(y_test,y_pred)
print("Model Accuracy : ",accuracy)

new_student = pd.DataFrame({
    'StudyHours' : [5],
    'Attendance' : [75]
})

prediction = pipeline.predict(new_student)

print("Pass Prediction (1 = Pass, 0 = Fail) : ",prediction[0])