import pandas as pd
import streamlit as st
import joblib

model = joblib.load(r'C:\Users\Daniel\Downloads\ExtraTreesModel.joblib')

columns = ['bedrooms', 'calendar_updated', 'latitude', 'accommodates',
       'days_host_since', 'longitude', 'bathrooms', 'n_amenities',
       'extra_people', 'minimum_nights', 'beds', 'room_type_Entire home/apt',
       'host_listings_count', 'num_host_verifications',
       "host_verifications_'reviews'", 'cancellation_policy_flexible',
       "host_verifications_'email'", "host_verifications_'jumio'"]

x_num = {'n_bedrooms': 0, 'calendar_updated': 0, 'latitude':0, 'accommodates': 0, 
'days_host_since': 0, 'longitude': 0, 'bathrooms': 0, 'n_amenities': 0, 'extra_people': 0, 
'minimum_nights': 0, 'n_beds': 0, 'host_listings_count': 0, 'num_host_verifications': 0}

x_tf = {"host_verifications_'reviews'":0, 'cancellation_policy_flexible' : 0,
       "host_verifications_'email'":0, "host_verifications_'jumio'":0}

        
dicio = {}

for item in x_num:
    if item == 'latitude' or item == 'longitude':
        value = st.number_input(f'{item}', step=0.00001, value=0.0, format="%.5f")
    elif item == 'extra_people':
        value = st.number_input(f'{item}', step=0.01, value=0.0)
    else:
        value = st.number_input(f'{item}', step=1, value=0)
    x_num[item] = value

for item in x_tf:
    value = st.selectbox(f'{item}', ('Yes', 'No'))
    if value == "Yes":
        x_tf[item] = 1
    else:
        x_tf[item] = 0
    
    
buttom = st.button('Prever Valor do Imóvel')

if buttom:

    dicio.update(x_num)
    dicio.update(x_tf)

    x_values = pd.DataFrame(dicio, index=[0])

    model = joblib.load(r'C:\Users\Daniel\Downloads\ExtraTreesModel.joblib')

    preco = model.predict(x_values)

    st.write(preco[0])