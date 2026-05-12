import os
import json
import pandas as pd
# This is map/insurance
def map_insur():
  path="pulse/data/map/insurance/country/india/state/" # Added trailing slash here
  map_state_list=os.listdir(path)
  map_state_list

  clm={'State':[], 'Year':[],'Quater':[],'entity_name':[], 'Transacion_count':[], 'Transacion_amount':[]}

  for i in map_state_list:
    p_i=path+i+"/"
    map_yr=os.listdir(p_i)
    for j in map_yr:
        p_j=p_i+j+"/"
        map_yr_list=os.listdir(p_j)
        for k in map_yr_list:
            p_k=p_j+k
            Data=open(p_k,'r')
            D=json.load(Data)
            if 'hoverData' in D['data'] and D['data']['hoverData'] is not None: # Added check here
                for z in D['data']['hoverData']:
                   try:
                     Name=z['name']
                     count=z['metric'][0]['count']
                     amount=z['metric'][0]['amount']
                     clm['entity_name'].append(Name)
                     clm['Transacion_count'].append(count)
                     clm['Transacion_amount'].append(amount)
                     clm['State'].append(i)
                     clm['Year'].append(j)
                     clm['Quater'].append(int(k.strip('.json')))
                   except:
                     pass
#Succesfully created a dataframe
  return pd.DataFrame(clm)


# This is map/transaction
def map_trans():
 path="pulse/data/map/transaction/hover/country/india/state/" # Added trailing slash here
 map_state_list=os.listdir(path)
 map_state_list

 clm={'State':[], 'Year':[],'Quater':[],'entity_name':[], 'Transacion_count':[], 'Transacion_amount':[]}

 for i in map_state_list:
    p_i=path+i+"/"
    map_yr=os.listdir(p_i)
    for j in map_yr:
        p_j=p_i+j+"/"
        map_yr_list=os.listdir(p_j)
        for k in map_yr_list:
            p_k=p_j+k
            Data=open(p_k,'r')
            D=json.load(Data)
            if 'hoverData' in D['data'] and D['data']['hoverData'] is not None: # Added check here
                for z in D['data']['hoverData']:
                   try:
                     Name=z['name']
                     count=z['metric'][0]['count']
                     amount=z['metric'][0]['amount']
                     clm['entity_name'].append(Name)
                     clm['Transacion_count'].append(count)
                     clm['Transacion_amount'].append(amount)
                     clm['State'].append(i)
                     clm['Year'].append(j)
                     clm['Quater'].append(int(k.strip('.json')))
                   except:
                     pass
#Succesfully created a dataframe
 return pd.DataFrame(clm)

# This is map/user
def map_user():
 path="pulse/data/map/user/hover/country/india/state/" # Fixed: Added trailing slash
 map_state_list=os.listdir(path)

 clm={'State':[], 'Year':[],'Quater':[],"Registered_Users": [], 'App_Opens':[]}

 for i in map_state_list:
    p_i=path+i+"/"
    map_yr=os.listdir(p_i)
    for j in map_yr:
        p_j=p_i+j+"/"
        map_yr_list=os.listdir(p_j)
        for k in map_yr_list:
            p_k=p_j+k
            Data=open(p_k,'r')
            D=json.load(Data)
            if 'hoverData' in D['data'] and D['data']['hoverData'] is not None:
                for z in D['data']['hoverData']:
                   try:
                     # Extracting correct keys for map/user
                     reg_users = z['metric'][0]['registeredUsers']
                     app_opens = z['metric'][0]['appOpens']
                     clm['Registered_Users'].append(reg_users)
                     clm['App_Opens'].append(app_opens)
                     clm['State'].append(i)
                     clm['Year'].append(j)
                     clm['Quater'].append(int(k.strip('.json')))
                   except:
                     pass
#Succesfully created a dataframe
 return pd.DataFrame(clm)

def get_map_data():

    mf1 = map_trans()
    mf2 = map_insur()
    mf3 = map_user()

    mf = pd.concat([mf1, mf2, mf3], ignore_index=True)

    return mf

