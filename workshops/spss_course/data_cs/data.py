import numpy as np, pandas as pd, pyreadstat
rng = np.random.default_rng(2027); n = 400
region = rng.choice([1,2,3,4], n, p=[.35,.25,.22,.18])
gender = rng.choice([1,2], n, p=[.48,.52])
age = np.clip(np.round(rng.normal(37,10,n)),20,70).astype(int)
marital = np.where(age<27, rng.choice([1,2],n,p=[.7,.3]), rng.choice([1,2,3],n,p=[.18,.72,.10]))
educ = rng.choice([1,2,3,4], n, p=[.18,.22,.40,.20])
sector = rng.choice([1,2,3,4,5], n, p=[.28,.20,.24,.14,.14])
employ = rng.choice([1,2,3,4], n, p=[.45,.30,.12,.13])
hh = np.clip(np.round(rng.normal(5,2,n)),1,12).astype(int)
# income (USD/month), skewed, depends on education & employment
base = 600 + 350*educ + np.select([employ==1,employ==2,employ==3,employ==4],[500,300,450,-700]) + 8*(age-37)
income = np.round(np.clip(base*np.exp(rng.normal(0,.35,n)),150,12000),-1)
expenses = np.round(np.clip(income*rng.normal(.82,.15,n) + 40*hh,100,None),-1)
savings_pct = np.clip(np.round(100*(income-expenses)/income),-40,60)
has_debt = (rng.random(n) < 1/(1+np.exp(-( -0.3 + 0.002*(expenses-income) + 0.15*(hh-5))))).astype(int)
# financial literacy workshop (random half) and knowledge pre/post (0-20)
workshop = rng.choice([0,1], n)
know_pre = np.clip(np.round(rng.normal(9 + 0.8*educ,2.6,n)),0,20).astype(int)
know_post = np.clip(np.round(know_pre + 0.6 + 2.8*workshop + rng.normal(0,1.6,n)),0,20).astype(int)
# financial stress latent
stress = (-0.0006*(income-2000) + 0.5*has_debt + 0.08*(hh-5) - 0.02*savings_pct + rng.normal(0,.8,n))
def item(lat,w,noise=.8,rev=False):
    x = 3 + w*lat + rng.normal(0,noise,n)
    if rev: x = 6-x
    return np.clip(np.round(x),1,5).astype(int)
fs1=item(stress,.9); fs2=item(stress,.85); fs3=item(stress,.9); fs4=item(stress,.8,rev=True); fs5=item(stress,.85)
# health
pa_days = np.clip(np.round(rng.gamma(2,1.2,n)),0,7).astype(int)
bmi = np.round(np.clip(rng.normal(27.5 - .25*pa_days + .03*(age-37),4.2,n),17,45),1)
chronic = (rng.random(n) < 1/(1+np.exp(-(-2.2 + .05*(age-37) + .08*(bmi-27.5) + .25*(stress>0.5))))).astype(int)
sleep = np.round(np.clip(rng.normal(6.8 - .25*stress,1,n),3.5,10),1)
smoker = (rng.random(n) < np.where(gender==1,.24,.06)).astype(int)
# wellbeing items (1-5), depends on stress, activity, sleep, chronic
wlat = -0.55*stress + 0.12*pa_days + 0.2*(sleep-6.8) - 0.35*chronic + rng.normal(0,.7,n)
wb1=item(wlat,.9); wb2=item(wlat,.85); wb3=item(wlat,.9); wb4=item(wlat,.8); wb5=item(wlat,.85)
df = pd.DataFrame(dict(id=np.arange(1,n+1),region=region,gender=gender,age=age,marital=marital,education=educ,sector=sector,employment=employ,
  household_size=hh,income=income,expenses=expenses,savings_pct=savings_pct,has_debt=has_debt,workshop=workshop,know_pre=know_pre,know_post=know_post,
  fs1=fs1,fs2=fs2,fs3=fs3,fs4=fs4,fs5=fs5,wb1=wb1,wb2=wb2,wb3=wb3,wb4=wb4,wb5=wb5,bmi=bmi,chronic=chronic,activity_days=pa_days,sleep_hours=sleep,smoker=smoker))
df.to_csv('community_survey.csv', index=False)
L = {'id':'Respondent ID','region':'Region','gender':'Gender','age':'Age (years)','marital':'Marital status','education':'Highest education','sector':'Work sector',
 'employment':'Employment status','household_size':'People in household','income':'Monthly household income (USD)','expenses':'Monthly household expenses (USD)',
 'savings_pct':'Share of income saved (%)','has_debt':'Has a loan or debt','workshop':'Attended financial literacy workshop','know_pre':'Financial knowledge score before (0-20)',
 'know_post':'Financial knowledge score after (0-20)',
 'fs1':'I worry about meeting monthly expenses','fs2':'I lose sleep over money','fs3':'My debts feel overwhelming','fs4':'I feel in control of my finances','fs5':'An unexpected bill would be a crisis',
 'wb1':'I have felt cheerful and in good spirits','wb2':'I have felt calm and relaxed','wb3':'I have felt active and vigorous','wb4':'I woke up feeling fresh and rested','wb5':'My daily life is filled with things that interest me',
 'bmi':'Body mass index (kg/m2)','chronic':'Has a chronic condition','activity_days':'Days with 30+ min physical activity (last week)','sleep_hours':'Average sleep (hours/night)','smoker':'Current smoker'}
lik={1:'Strongly disagree',2:'Disagree',3:'Neutral',4:'Agree',5:'Strongly agree'}
V={'region':{1:'Capital',2:'North',3:'South',4:'Interior'},'gender':{1:'Male',2:'Female'},'marital':{1:'Single',2:'Married',3:'Divorced/widowed'},
 'education':{1:'Secondary or less',2:'Diploma',3:"Bachelor's",4:'Postgraduate'},'sector':{1:'Education',2:'Health',3:'Business/administration',4:'Engineering/technical',5:'Other'},
 'employment':{1:'Government',2:'Private',3:'Self-employed',4:'Not employed/student'},'has_debt':{0:'No',1:'Yes'},'workshop':{0:'No',1:'Yes'},'chronic':{0:'No',1:'Yes'},'smoker':{0:'No',1:'Yes'}}
for c in ['fs1','fs2','fs3','fs4','fs5','wb1','wb2','wb3','wb4','wb5']: V[c]=lik
M={c:'scale' for c in df}; M.update({k:'nominal' for k in ['id','region','gender','marital','sector','employment','has_debt','workshop','chronic','smoker']}); M['education']='ordinal'
for c in ['fs1','fs2','fs3','fs4','fs5','wb1','wb2','wb3','wb4','wb5']: M[c]='ordinal'
pyreadstat.write_sav(df,'community_survey.sav',column_labels=L,variable_value_labels=V,variable_measure=M)
df.to_excel('community_survey.xlsx',index=False)
print(df.describe().T[['mean','std','min','max']].round(2))
