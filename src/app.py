import requests
def get_rate_currency(base,target):
    url=f'https://api.exchangerate-api.com/v4/latest/{base}'
    response=requests.get(url)
    if response.status_code!=200:
        return"Error"
    else:
        response=response.json()
        rate=response['rates'][target]
        return rate
base=input("Enter base currency:").upper()
target=input("Enter target currency:").upper()
rate=get_rate_currency(base,target)
print(f'rate conversion {base}to {target} is {rate}')
def get_conversion_get(base):
    url=f"https://api.exchangerate-api.com/v4/latest/{base}"
    response=requests.get(url)
    if response.status_code!=200:
        return"Error"
    else:
        response=response.json()
        rate=response['Date']
        return rate
base=input()
    