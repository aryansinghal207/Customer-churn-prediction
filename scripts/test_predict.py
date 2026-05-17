import time
import requests

url = 'http://127.0.0.1:5000/predict'
payload = {
    'age': '40',
    'gender': 'Male',
    'tenure': '3',
    'CreditScore': '600',
    'IsActiveMember': '1',
    'Geography': 'France',
    'NumOfProducts': 'One'
}

for i in range(15):
    try:
        r = requests.post(url, data=payload, timeout=5)
        print('STATUS', r.status_code)
        print(r.text[:2000])
        break
    except Exception as e:
        print('Attempt', i+1, 'failed, retrying...')
        time.sleep(1)
else:
    print('Failed to contact server after retries')
