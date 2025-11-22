import pandas as pd

def load_data(data):
    dataframe = pd.DataFrame(data)
    dataframe.to_csv("estudiantesunq.csv", index=False, encoding="utf-8")
    print("Datos guardados en estudiantesunq.csv")
    
def get_grouped_by_career(data, column):
    
    dataframe = pd.DataFrame(data)
        
    grupo = dataframe.groupby("carrera")[column].mean()
    return grupo
