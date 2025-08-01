import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score

df=pd.read_csv('data/churn_data.csv')
X=df[['usage','tenure','support_calls','monthly_charge']]
y=df['churn']
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)
model=RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train,y_train)
preds=model.predict(X_test)
print('Accuracy:', accuracy_score(y_test,preds))
print('Classification Report:')
print(classification_report(y_test,preds))
