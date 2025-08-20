import pandas as pd
import numpy as np
import matplotlib as plt
from matplotlib.pyplot import figure, show
import seaborn as sns
from seaborm import countplot
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix 

def WinePredictor(datapath):
    df = pd.read_csv(datapath)
    
    print(df.head())
    print(df.shape)
    
    df.dropna(inplace = True)
    
    x = df.drop(columns = ['class'])
    y = df['class']
    
    scaler = StandardScaler()
    x_scaler = scaler.fit_transform(x)
    
    x_train, x_test, y_train, y_test = train_test_split(x_scale , y , test_size = 0.2 , random_size = 42)
    model = KNeighborClassifier(n_neighbors =5)
    
    model.fit(x_train,y_train)
    y_pred = model.predict(x_test) 
    
    accuracy = accuracy_score(y_test,y_pred)
    
    print("Accuracy score is :",accuracy)
    
    
    
def main():
    WinePredictor("WinePredictor.csv")
    
    
if __name__ == "__main__":
    main()