import streamlit as st
import pandas as ps
import pickle as p
import numpy as np
import pandas as pd
pipe=p.load(open("pipe.pkl",'rb'))
model=p.load(open("model.pkl",'rb'))
st.title("Laptop price prediction")
company=st.selectbox('Brand',model['Company'].unique())
type=st.selectbox('Type',model['TypeName'].unique())
ram=st.selectbox('Ram(in GB)',model['Ram'].unique())
os=st.selectbox('OS',model['OpSys'].unique())
weight=st.number_input('Enter weight of laptop')
size=st.number_input('Enter size')
cpu=st.selectbox('Cpu name',model['Cpu name'].unique())
gpu=st.selectbox('Gpu name',model['Gpu name'].unique())
touch=st.selectbox('Touchscreen',['YES','NO'])
ips=st.selectbox('Ips panel',['YES','NO'])
hdd=st.selectbox('HDD',model['HDD'].unique())
ssd=st.selectbox('SSD',model['SSD'].unique())
scs=st.number_input('Enter size of screen ')
pixel=st.selectbox('Pixels',["800x480","1024x576","1024x600","1024x768","1152x768","1280x720","1280x768","1280x800","1360x768","1366x768","1400x900","1400x1050","1440x900","1536x864","1600x900","1600x1200","1680x1050","1920x1080","1920x1200","2240x1400","2256x1504","2560x1440","2560x1600","2880x1800","3000x2000","3200x1800","3840x2160","4096x2160","3456x2234","3024x1964","6016x3384"])
if st.button('Predict price'):
    xres=pixel.split('x')[0]
    yres=pixel.split('x')[1]
    ppi=((int(xres)**2+int(yres)**2)**(1/2))/scs
    if touch=="YES":
        touch=1
    else:
        touch=0
    if ips=="YES":
        ips=1
    else:
        ips=0
    df = pd.DataFrame([{
        'Company': company,
        'TypeName': type,
        'Ram': ram,
        'OpSys': os,
        'Weight': weight,
        'Touchscreen': 1 if touch == "YES" else 0,
        'Ips': 1 if ips == "YES" else 0,
        'ppi': ppi,
        'Size': size,
        'Cpu name': cpu,
        'ScreenSize': scs,
        'HDD': hdd,
        'SSD': ssd,
        'Gpu name': gpu
    }])
    pred = pipe.predict(df)
    pred = np.exp(pred)
    st.title(f"Predicted Price: ₹{int(pred[0])}")
    st.write(pred)