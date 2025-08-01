import pandas as pd, numpy as np, os

def generate_churn_data(n=1000):
    np.random.seed(1)
    data=[]
    for i in range(n):
        usage=round(np.random.exponential(scale=100),2)
        tenure=np.random.randint(1,60)
        support_calls=np.random.poisson(1)
        monthly_charge=round(20 + usage*0.05,2)
        churn=1 if (support_calls>2 and tenure<12) or (usage<20 and tenure<6) else 0
        data.append({'customer_id':f"CUST{i+1000}", 'usage':usage, 'tenure':tenure, 'support_calls':support_calls, 'monthly_charge':monthly_charge, 'churn':churn})
    df=pd.DataFrame(data)
    os.makedirs('data',exist_ok=True)
    df.to_csv('data/churn_data.csv', index=False)
    print('Churn dataset generated at data/')


if __name__=='__main__':
    generate_churn_data()
