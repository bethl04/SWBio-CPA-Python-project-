#Install effect size package if not alreeady installed- run seperately and restart session 
!pip install pingouin

#Import libraries and data
#All data and README file are uploaded to my github respository and explained 

import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf
import statsmodels.api as sm
import seaborn as sns
import pingouin as pg

dataav = pd.read_csv('/content/python data.csv')
datatimes = pd.read_csv('/content/python data project.csv')

#Fitting a linear mixed effects model to determine if CPA is predicted by treatment group. This is part one- therefore doesn't require merged data set as only looking at 30 minute data
#For definitions of data terms see README

model = smf.mixedlm(" CPA ~ Treatment + sideC2 + Farm + sex", dataav, groups=dataav["group"]) 
result = model.fit()

#model checks- points are indepednet (any non-independence accounted for by group as random effect in model)
#test for normally distributed residuals 
sns.displot(result.resid, bins = 15)
sm.qqplot(result.resid, line="s") 
plt.show()
sns.relplot(x=result.fittedvalues, y=result.resid) #tests for linearity and homoscedasticity
plt.axhline(0)

#Summary of model
print(result.summary())

# part 2- effect size per minute 
#dataav contains the CPA results for calves in each group; datatimes contains the times for each colour for each minute for each calf, and so these need to be merged
merged = pd.merge(datatimes, dataav[["Calf_ID", "Treatment", "sideC2", "Farm", "group", "C2pen", "CPA", "Hab_time_for_c2_pen"]], on="Calf_ID")
c2 = merged[merged["pen"] == merged["C2pen"]]

#Calculate CPA for each minute that takes into acount baseline preference 
for t in range(1, 31):
     c2["CPA_" + str(t)] = c2["min_" + str(t)] - c2["Hab_time_for_c2_pen"] * t / 15
  
#Run model 30 times, one for each minute
cohensdvalues = []
dlow = []
dhigh = []
for t in range(1, 31):
    fit = smf.mixedlm("CPA_" + str(t) + " ~ Treatment + sideC2 + Farm", data = c2, groups=c2["group"]).fit()

     # Treatment effect and 95% CI from the models
    treatment = "Treatment[T.M]"   
    treatmenteffect = fit.params[treatment] #Gets treatment effect from model
    CI = fit.conf_int(alpha=0.05) #Makes 95% CI table 
    CIlow = CI.loc[treatment, 0]
    CIhigh = CI.loc[treatment, 1]
  
    # Variance and total SD from the models
    withingroupvar = fit.scale #From scale in summary                         
    betweengroupvar = fit.cov_re.iloc[0, 0] #From Group var in summary 
    totalsd = np.sqrt(withingroupvar + betweengroupvar)
  
  #Effect size like Cohens d 

    cohensdvalues.append (treatmenteffect / totalsd) #append to add to list not rewrite each time
    dlow.append (CIlow / totalsd)
    dhigh.append (CIhigh / totalsd)

#Plot effecct size by minute
x = range(1, 31)
plt.plot(x, cohensdvalues, marker = "o")
plt.fill_between(x, dlow, dhigh, alpha = 0.2) # alpha = how shaded CI is
plt.axhline(0, color="black", linestyle="dotted")
plt.xlabel("Cumulative Test Time (min)")
plt.ylabel("Model Adjusted Effect Size")
plt.show()

#Modelling raw data for comparison 
#Cohens d for each minute 
cohensdvals = []
for m in range(1, 31):
  C = c2.loc[c2["Treatment"] == "C", "min_" + str(m)] #Gets values for control calves and saves 
  M = c2.loc[c2["Treatment"] == "M", "min_" + str(m)] #Gets values for melox calves and saves 
  cohensdvals.append(pg.compute_effsize(M, C, eftype="cohen")) #M-C / pooled sd = cohen's d, using installed effect size library

#Plot
plt.plot(range(1, 31), cohensdvals, marker="o")
plt.axhline(0, color="black", linestyle="dotted")
plt.xlabel("Cumulative Test Time (min)")
plt.ylabel("Effect size")
plt.show()
