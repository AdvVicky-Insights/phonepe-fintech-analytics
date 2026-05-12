import pandas as pd
import json
import os

# ---------------- INSURANCE ----------------
def Agg_insur():
    path = "pulse/data/aggregated/insurance/country/india/state/"

    clm={'State':[], 'Year':[],'Quater':[],
         'Transacion_type':[], 'Transacion_count':[], 'Transacion_amount':[]}

    for i in os.listdir(path):
        for j in os.listdir(path+i):
            for k in os.listdir(path+i+"/"+j):

                with open(path+i+"/"+j+"/"+k,'r') as Data:
                    D=json.load(Data)

                    try:
                        for z in D['data']['transactionData']:
                            clm['State'].append(i)
                            clm['Year'].append(int(j))
                            clm['Quater'].append(int(k.strip('.json')))
                            clm['Transacion_type'].append(z['name'])
                            clm['Transacion_count'].append(z['paymentInstruments'][0]['count'])
                            clm['Transacion_amount'].append(z['paymentInstruments'][0]['amount'])
                    except:
                        pass

    return pd.DataFrame(clm)


# ---------------- TRANSACTION ----------------
def Agg_trans():
    path = "pulse/data/aggregated/transaction/country/india/state/"

    clm={'State':[], 'Year':[],'Quater':[],
         'Transacion_type':[], 'Transacion_count':[], 'Transacion_amount':[]}

    for i in os.listdir(path):
        for j in os.listdir(path+i):
            for k in os.listdir(path+i+"/"+j):

                with open(path+i+"/"+j+"/"+k,'r') as Data:
                    D=json.load(Data)

                    try:
                        for z in D['data']['transactionData']:
                            clm['State'].append(i)
                            clm['Year'].append(int(j))
                            clm['Quater'].append(int(k.strip('.json')))
                            clm['Transacion_type'].append(z['name'])
                            clm['Transacion_count'].append(z['paymentInstruments'][0]['count'])
                            clm['Transacion_amount'].append(z['paymentInstruments'][0]['amount'])
                    except:
                        pass

    return pd.DataFrame(clm)


# ---------------- USER ----------------
def Agg_user():
    path = "pulse/data/aggregated/user/country/india/state/"

    clm={'State':[], 'Year':[],'Quater':[],
         'Transacion_type':[], 'Transacion_count':[], 'Transacion_amount':[]}

    for i in os.listdir(path):
        for j in os.listdir(path+i):
            for k in os.listdir(path+i+"/"+j):

                with open(path+i+"/"+j+"/"+k,'r') as Data:
                    D=json.load(Data)

                    if D['data']['usersByDevice'] is not None:
                        for z in D['data']['usersByDevice']:
                            try:
                                clm['State'].append(i)
                                clm['Year'].append(int(j))
                                clm['Quater'].append(int(k.strip('.json')))
                                clm['Transacion_type'].append("user")
                                clm['Transacion_count'].append(z['count'])
                                clm['Transacion_amount'].append(0)
                            except:
                                pass

    return pd.DataFrame(clm)


# ---------------- FINAL COMBINE ----------------
def get_agg_data():

    af1 = Agg_trans()
    af2 = Agg_insur()
    af3 = Agg_user()

    af= pd.concat([af1, af2, af3], ignore_index=True)

    return af