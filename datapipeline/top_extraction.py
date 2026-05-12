import os
import json
import pandas as pd

# This is Top tracsaction
def top_trans():
 path="pulse/data/top/transaction/country/india/state/" # Added trailing slash here
 top_state_list=os.listdir(path)
 top_state_list


 clm = {
    "State": [],
    "Year": [],
    "Quater": [],
    "Level": [],          # state / district / pincode
    "Entity_Name": [],
    "Count": [],
    "Amount": []
     }

 state_list = os.listdir(path)

 for i in state_list:
    p_i = path + i + "/"
    year_list = os.listdir(p_i)

    for j in year_list:
        p_j = p_i + j + "/"
        file_list = os.listdir(p_j)

        for k in file_list:
            p_k = p_j + k

            with open(p_k, 'r') as Data:
                D = json.load(Data)

                try:
                    data = D['data']

                    # -------------------------------
                    # STATE DATA
                    # -------------------------------
                    for item in data.get('states') or []:
                        clm['State'].append(i)
                        clm['Year'].append(int(j))
                        clm['Quater'].append(int(k.strip('.json')))
                        clm['Level'].append("State")
                        clm['Entity_Name'].append(item['entityName'])
                        clm['Count'].append(item['metric']['count'])
                        clm['Amount'].append(item['metric']['amount'])

                    # -------------------------------
                    # DISTRICT DATA
                    # -------------------------------
                    for item in data.get('districts') or []:
                        clm['State'].append(i)
                        clm['Year'].append(int(j))
                        clm['Quater'].append(int(k.strip('.json')))
                        clm['Level'].append("District")
                        clm['Entity_Name'].append(item['entityName'])
                        clm['Count'].append(item['metric']['count'])
                        clm['Amount'].append(item['metric']['amount'])

                    # -------------------------------
                    # PINCODE DATA
                    # -------------------------------
                    for item in data.get('pincodes') or []:
                        clm['State'].append(i)
                        clm['Year'].append(int(j))
                        clm['Quater'].append(int(k.strip('.json')))
                        clm['Level'].append("Pincode")
                        clm['Entity_Name'].append(item['entityName'])
                        clm['Count'].append(item['metric']['count'])
                        clm['Amount'].append(item['metric']['amount'])

                except KeyError:
                    pass

# Final DataFrame
    return pd.DataFrame(clm)





# This is Top user
def top_user():
 path="pulse/data/top/user/country/india/state/" # Added trailing slash here
 top_state_list=os.listdir(path)
 top_state_list



 clm={
    'State':[], 'Year':[],'Quater':[],
    "Entity_Name": [],
    "Registered_Users": []
     }

 for i in os.listdir(path):
    for j in os.listdir(path+i+"/"):
        for k in os.listdir(path+i+"/"+j+"/"):

            with open(path+i+"/"+j+"/"+k,'r') as Data:
                D=json.load(Data)

                try:
                    data = D['data']

                    for item in data.get('states') or []:
                        clm['State'].append(i)
                        clm['Year'].append(int(j))
                        clm['Quater'].append(int(k.strip('.json')))
                        clm['Entity_Name'].append(item['name'])
                        clm['Registered_Users'].append(item['registeredUsers'])

                    for item in data.get('districts') or []:
                        clm['State'].append(i)
                        clm['Year'].append(int(j))
                        clm['Quater'].append(int(k.strip('.json')))
                        clm['Entity_Name'].append(item['name'])
                        clm['Registered_Users'].append(item['registeredUsers'])

                    for item in data.get('pincodes') or []:
                        clm['State'].append(i)
                        clm['Year'].append(int(j))
                        clm['Quater'].append(int(k.strip('.json')))
                        clm['Entity_Name'].append(item['name'])
                        clm['Registered_Users'].append(item['registeredUsers'])

                except:
                    pass


# Final DataFrame
 return pd.DataFrame(clm)


# this is top insurance
def top_insur():
  path="pulse/data/top/insurance/country/india/state/" # Added trailing slash here
  top_state_list=os.listdir(path)
  top_state_list

  clm = {
    "State": [],
    "Year": [],
    "Quater": [],
    "Level": [],          # state / district / pincode
    "Entity_Name": [],
    "Count": [],
    "Amount": []
    }

  state_list = os.listdir(path)

  for i in state_list:
    p_i = path + i + "/"
    year_list = os.listdir(p_i)

    for j in year_list:
        p_j = p_i + j + "/"
        file_list = os.listdir(p_j)

        for k in file_list:
            p_k = p_j + k

            with open(p_k, 'r') as Data:
                D = json.load(Data)

                try:
                    data = D['data']

                    # -------------------------------
                    # STATE DATA
                    # -------------------------------
                    for item in data.get('states') or []:
                        clm['State'].append(i)
                        clm['Year'].append(int(j))
                        clm['Quater'].append(int(k.strip('.json')))
                        clm['Level'].append("State")
                        clm['Entity_Name'].append(item['entityName'])
                        clm['Count'].append(item['metric']['count'])
                        clm['Amount'].append(item['metric']['amount'])

                    # -------------------------------
                    # DISTRICT DATA
                    # -------------------------------
                    for item in data.get('districts') or []:
                        clm['State'].append(i)
                        clm['Year'].append(int(j))
                        clm['Quater'].append(int(k.strip('.json')))
                        clm['Level'].append("District")
                        clm['Entity_Name'].append(item['entityName'])
                        clm['Count'].append(item['metric']['count'])
                        clm['Amount'].append(item['metric']['amount'])

                    # -------------------------------
                    # PINCODE DATA
                    # -------------------------------
                    for item in data.get('pincodes') or []:
                        clm['State'].append(i)
                        clm['Year'].append(int(j))
                        clm['Quater'].append(int(k.strip('.json')))
                        clm['Level'].append("Pincode")
                        clm['Entity_Name'].append(item['entityName'])
                        clm['Count'].append(item['metric']['count'])
                        clm['Amount'].append(item['metric']['amount'])

                except KeyError:
                    pass
# Final DataFrame
  return pd.DataFrame(clm)



def get_top_data():

    tf1 = top_trans()
    tf2 = top_insur()
    tf3 = top_user()

    tf = pd.concat([tf1, tf2, tf3], ignore_index=True)

    return tf
