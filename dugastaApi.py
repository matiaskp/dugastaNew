import pandas as pd
import requests
import ast 
import os 
env_var = os.environ.get('BEARER_TKN_DUGASTA')
headers = {
    "Authorization": env_var,
    "AppId": "8",
    "Host": "api.macrosales.ae"
}
urlFour = "https://api.macrosales.ae/v2/estateBuy/list"
payloadFour = {
    "updated_from": "2023-08-24 00:00:00",
    "updated_to": "2025-08-05 23:59:59",
    "show_integrations": True
}
response = requests.post(urlFour,headers=headers,json=payloadFour,verify=False)
data = response.json()
df = pd.DataFrame(data)
df['buys'] = df['buys'].apply(lambda x: ast.literal_eval(x) if isinstance(x, str) else x)

buys_expanded = pd.json_normalize(df['buys'])

df_clean = pd.concat([df.drop(columns=['buys']), buys_expanded], axis=1)
df_clean.columns = df_clean.columns.str.replace('.', '_')
print(df_clean)

#df_clean.to_excel('totalDataDugasta.xlsx')