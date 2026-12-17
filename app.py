import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Titanic EDA | Project 01", page_icon="🚢", layout="wide")
st.title("🚢 Exploratory Data Analysis on Titanic")
st.caption("Project 01 • Pandas data cleaning, descriptive statistics and aggregation")

DATA_URL = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"

@st.cache_data
def load_titanic():
    return pd.read_csv(DATA_URL)

upload = st.sidebar.file_uploader("Upload a CSV (optional)", type=["csv"])
try:
    df = pd.read_csv(upload) if upload else load_titanic()
except Exception as e:
    st.error("Could not load the online Titanic sample. Upload a Titanic CSV to continue.")
    st.exception(e)
    st.stop()

st.sidebar.success("Data loaded: " + (upload.name if upload else "Titanic training dataset"))
df.columns = [str(c).strip() for c in df.columns]
for lower, proper in [("survived","Survived"),("sex","Sex"),("pclass","Pclass"),("age","Age")]:
    if proper not in df.columns and lower in df.columns:
        df.rename(columns={lower: proper}, inplace=True)

st.header("1. Dataset overview")
a,b,c = st.columns(3)
a.metric("Rows", f"{len(df):,}")
b.metric("Columns", f"{df.shape[1]:,}")
c.metric("Duplicate rows", f"{df.duplicated().sum():,}")
with st.expander("DataFrame head()", expanded=True):
    st.dataframe(df.head(), use_container_width=True)
with st.expander("DataFrame info()"):
    info = pd.DataFrame({"Column":df.columns, "Non-null":df.notna().sum().values,
                         "Missing":df.isna().sum().values, "Data type":df.dtypes.astype(str).values})
    st.dataframe(info, use_container_width=True)
with st.expander("DataFrame describe()"):
    st.dataframe(df.describe(include="all").transpose(), use_container_width=True)

st.header("2. Missing values and duplicates")
missing = pd.DataFrame({"Missing values":df.isna().sum(),
                        "Missing (%)":(df.isna().mean()*100).round(2)}).sort_values("Missing values",ascending=False)
left,right = st.columns(2)
left.dataframe(missing, use_container_width=True)
fig,ax = plt.subplots()
missing[missing["Missing values"]>0]["Missing values"].plot(kind="bar",ax=ax)
ax.set_ylabel("Missing count"); ax.set_xlabel("Column"); ax.tick_params(axis="x",rotation=45)
right.pyplot(fig); plt.close(fig)

cleaned = df.drop_duplicates().copy()
before = cleaned.isna().sum()
for col in ["Age","Fare"]:
    if col in cleaned.columns:
        cleaned[col] = cleaned[col].fillna(cleaned[col].median())
if "Embarked" in cleaned.columns:
    modes = cleaned["Embarked"].mode()
    if not modes.empty:
        cleaned["Embarked"] = cleaned["Embarked"].fillna(modes.iloc[0])
st.write(f"Exact duplicate rows removed: **{len(df)-len(cleaned)}**")
st.dataframe(pd.DataFrame({"Missing before":before,"Missing after":cleaned.isna().sum()}),use_container_width=True)
st.caption("Cleaning is performed on a copy; the original dataset is preserved.")

st.header("3. Grouping and aggregation")
if "Survived" in cleaned.columns:
    if "Sex" in cleaned.columns:
        st.subheader("Survival by gender")
        g = cleaned.groupby("Sex")["Survived"].agg(Passengers="count",Survival_rate="mean")
        g["Survival rate (%)"] = (g.pop("Survival_rate")*100).round(2)
        st.dataframe(g,use_container_width=True)
        fig,ax=plt.subplots(); sns.barplot(data=cleaned,x="Sex",y="Survived",errorbar=None,ax=ax)
        ax.set_ylabel("Survival rate"); st.pyplot(fig); plt.close(fig)
    if "Pclass" in cleaned.columns:
        st.subheader("Survival by passenger class")
        g=cleaned.groupby("Pclass")["Survived"].agg(Passengers="count",Survival_rate="mean")
        g["Survival rate (%)"]=(g.pop("Survival_rate")*100).round(2)
        st.dataframe(g,use_container_width=True)
        fig,ax=plt.subplots(); sns.barplot(data=cleaned,x="Pclass",y="Survived",errorbar=None,ax=ax)
        ax.set_ylabel("Survival rate"); st.pyplot(fig); plt.close(fig)
    if "Age" in cleaned.columns:
        st.subheader("Survival by age group")
        cleaned["Age group"]=pd.cut(cleaned["Age"],[0,12,18,35,60,100],
                                    labels=["Child","Teen","Adult","Middle age","Senior"],include_lowest=True)
        g=cleaned.groupby("Age group",observed=False)["Survived"].agg(Passengers="count",Survival_rate="mean")
        g["Survival rate (%)"]=(g.pop("Survival_rate")*100).round(2)
        st.dataframe(g,use_container_width=True)
    fig,ax=plt.subplots(); cleaned["Survived"].value_counts().sort_index().plot(kind="bar",ax=ax)
    ax.set_xlabel("Survived (0 = No, 1 = Yes)"); ax.set_ylabel("Passengers")
    st.pyplot(fig); plt.close(fig)
    st.subheader("Key observations")
    st.write(f"Overall survival rate: **{cleaned['Survived'].mean()*100:.2f}%**.")
else:
    st.warning("No 'Survived' column found. Upload the Titanic dataset for survival analysis.")

st.header("4. Download cleaned dataset")
st.download_button("Download cleaned CSV",cleaned.to_csv(index=False).encode("utf-8"),
                   "titanic_cleaned.csv","text/csv")
st.caption("Exploratory analysis only; this project does not train a prediction model.")
