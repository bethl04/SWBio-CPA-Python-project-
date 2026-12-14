# SWBio-CPA-Python-project-

Project overview/ description:

Conditioned Place Aversion is a promising method of assessing affective experience that has recently been applied to dairy calf welfare. However, some refinements to the method must be made to optimise this application. One of these is the duration of different elements of the CPA experiment, including the test phase. The aim of this project was to use a CPA dataset that investigated whether calves experience pain 2 days post-disbudding to investigate what the optimal duration of testing might be. 

Pre-requisites:

You will need to run this script in python on software such as google colab
You will also need to download both the datasets in this repository as well as the code file.

python data
This contains the experimental data including calf data.
Farm = Farm that the calf lived on (2 different farms)
Calf_ID	= Number of the calf 
group	= The group that the calf was run in
sex = The sex of the calf (H = heifer (female), B = bull (male)
sideC2 = The side that the calf was in for the second conditioning (L = left, R = right)
Treatment	= Treatment that the calf received (M = meloxicam- additional pain relief, C = control, no additional pain relief)
raw30	= CPA - the time that the calf spent in the second conditioning (treatment) pen for the full 30 minute duration of the test 
CPA	= A CPA measure that accounts for baseline preference (test - habituation) for the full 30 minute duration of the test 
Hab_time_for_c2_pen = time spent in second conditioning pen during habituation 
C2pen = Te colour that the calf was in for the second conditioning 

python data project 
This contains extracted data from the BORIS video files by minute (1-30), one row for each calf and each pen (blue and white).
Calf_ID = Number of the calf 
pen = conditioning pen colour (blue or white)
min_1 - min_30 = the time in seconds that each calf spent in each pen per minute 

You will need to install the following library ion not already installed, and then restart session:

!pip install pingouin

You will need to load the following libraries:

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf
import seaborn as sns
import pingouin as pg
import statsmodels.api as sm

Usage:

Upload both datasets and the code file into a program such as Google Colab and run all code cells

Output:

Model assumption visual check plots, model summary output, two plots of treatment effect size by test time: one of modelled data and one of non-modelled data 
