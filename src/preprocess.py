def preprocess_data(df):
    df["ExtraActivities"]=df["ExtraActivities"].map({
    "Yes":1,
    "No":0
    })
    df["MotivationLevel"]=df["MotivationLevel"].map({
    "Low":0,
    "Medium":1,
    "High":2
    })
    return df