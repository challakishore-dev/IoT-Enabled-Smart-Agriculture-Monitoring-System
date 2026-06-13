
import streamlit as st
import pandas as pd
import random

st.set_page_config(page_title="Smart Agriculture C", layout="wide")
st.title("🌱 Smart Agriculture Monitoring System")

zones = []
for zone in ["Zone A","Zone B","Zone C"]:
    soil=random.randint(20,90)
    temp=random.randint(20,40)
    hum=random.randint(40,90)
    water=random.randint(20,100)
    health=max(0,min(100,int((soil+hum+water)/3)))
    zones.append([zone,temp,hum,soil,water,health])

df=pd.DataFrame(zones,columns=["Zone","Temp","Humidity","Soil","Water","Health"])
st.dataframe(df,use_container_width=True)

st.subheader("Crop Health")
st.bar_chart(df.set_index("Zone")[["Health"]])

selected=df.iloc[0]
if selected["Soil"]<40:
    st.warning("Irrigation Recommended")
else:
    st.success("Irrigation Not Required")

hist=pd.DataFrame({
"Hour":["08","10","12","14","16","18"],
"Soil":[80,74,68,60,54,72]
})
st.line_chart(hist.set_index("Hour"))

st.download_button(
"Download CSV",
df.to_csv(index=False),
file_name="farm_report.csv",
mime="text/csv"
)
