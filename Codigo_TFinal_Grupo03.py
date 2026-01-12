# -*- coding: utf-8 -*-
"""
Created on Sun Dec 14 19:09:24 2025

@author: Grupo 03
Programacion R y Python 
Trabajo Final

"""


import pandas as pd
import numpy as np

df = pd.read_csv("data_for_analysis1.csv", encoding="latin1")


''''''''''''''''''''''''''''''''
df= df[df["formal"]==0]    #no formales, individuos en cuyo hogar no hay personas aseguradas
df["IFH-55"]= df["ifh"]-55
df["eleg"]= np.where(df["IFH-55"]<=0,1,0)  #### dummy de eleg segun IFH
df["agua"] = np.where (df["p1172_01"]<20,1,0)
df["elect"] = np.where (df["p1172_02"]<25,1,0)
df["SISefect"] = df["eleg"]*df["agua"]*df["elect"]   ###### dummy que indica si efectivamente le otorgaron el SIS


########   primera etapa de RDD Fuzzy ###########################
X = df[["IFH-55"]]
X["eleg"] = df["eleg"]
X["X3"] = X["IFH-55"]*X["eleg"]

# X['const'] = 1
X = sm.add_constant(X)
Y = df[["SISefect"]]



import matplotlib.pyplot as plt
import seaborn as sns

import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.stats.outliers_influence import variance_inflation_factor
import warnings; warnings.filterwarnings('ignore')
import Regression_functions   ####### tener el file de clases en directorio


model   = sm.OLS(Y, X)
results = model.fit()

# Resultados
print(results.summary())


# Fitted values
y_hat = results.predict()        ######## los y estimados que pasaran a la segunda etapa

############### segunda etapa de RDD fuzzy ################################

B = df[["IFH-55"]]
B["y_hat"] = y_hat
B = sm.add_constant(B)
W = df[["consultavalor"]]

model   = sm.OLS(W, B)
results = model.fit()

# Resultados
print(results.summary())  #resultados de consulta valor


'''""""""""""""""""""""""""'''  ############## segunda etapa para gastos en medicina 
R = df[["medicinasgasto"]]

model   = sm.OLS(R, B)
results = model.fit()

# Resultados
print(results.summary())    #resultado de gastos en medicina
















