import numpy as np, pandas as pd, pyreadstat
rng = np.random.default_rng(2026)
n = 180
clinic = rng.choice([1,2,3], n, p=[.35,.35,.30])
group = np.r_[np.zeros(90,int), np.ones(90,int)]; rng.shuffle(group)
gender = rng.choice([1,2], n, p=[.45,.55])
age = np.clip(np.round(rng.normal(54,10,n)),30,80).astype(int)
duration = np.clip(np.round(rng.gamma(2.2,3.2,n)),1,30).astype(int)
bmi = np.round(np.clip(rng.normal(31,4.5,n),20,46),1)
hba1c_pre = np.round(np.clip(rng.normal(8.6,1.1,n),6.8,12.5),1)
# adherence: days out of 30 taking meds, left-skewed
adh = np.clip(np.round(30 - rng.gamma(1.6,3.0,n) + 2.5*group),5,30).astype(int)
clinic_eff = np.select([clinic==1,clinic==2,clinic==3],[0.0,0.25,0.45])
drop = 0.15 + 0.75*group + 0.04*(adh-24) + clinic_eff + rng.normal(0,0.55,n)
hba1c_post = np.round(np.clip(hba1c_pre - drop,5.4,12.8),1)
# satisfaction items 1-5; sat3 negatively worded
latent = rng.normal(0,1,n) + 0.5*group
def item(w, noise=.75, rev=False):
    x = 3 + w*latent + rng.normal(0,noise,n)
    if rev: x = 6 - x
    return np.clip(np.round(x),1,5).astype(int)
sat1=item(.95); sat2=item(.9); sat3=item(.85,rev=True); sat4=item(1.0); sat5=item(.8)
df = pd.DataFrame(dict(id=np.arange(1,n+1),clinic=clinic,group=group,gender=gender,age=age,duration_yrs=duration,bmi=bmi,
    hba1c_pre=hba1c_pre,hba1c_post=hba1c_post,adherence_days=adh,sat1=sat1,sat2=sat2,sat3=sat3,sat4=sat4,sat5=sat5))
df.to_csv('diabetes_programme.csv',index=False)
labels={'id':'Patient ID','clinic':'Clinic','group':'Study group','gender':'Gender','age':'Age (years)','duration_yrs':'Years since diagnosis',
 'bmi':'Body mass index (kg/m2)','hba1c_pre':'HbA1c at baseline (%)','hba1c_post':'HbA1c after 3 months (%)','adherence_days':'Days medicines taken in last 30',
 'sat1':'The educator explained things clearly','sat2':'I feel more confident managing my diabetes','sat3':'The sessions were a waste of my time',
 'sat4':'I would recommend the programme','sat5':'The materials were easy to use'}
lik={1:'Strongly disagree',2:'Disagree',3:'Neutral',4:'Agree',5:'Strongly agree'}
vl={'clinic':{1:'North',2:'Central',3:'South'},'group':{0:'Usual care',1:'Education programme'},'gender':{1:'Male',2:'Female'}}
for s in ['sat1','sat2','sat3','sat4','sat5']: vl[s]=lik
mt={c:'scale' for c in df.columns}; mt.update({'clinic':'nominal','group':'nominal','gender':'nominal','id':'nominal'})
for s in ['sat1','sat2','sat3','sat4','sat5']: mt[s]='ordinal'
pyreadstat.write_sav(df,'diabetes_programme.sav',column_labels=labels,variable_value_labels=vl,variable_measure=mt)
# xlsx with readable header
with pd.ExcelWriter('diabetes_programme.xlsx') as w: df.to_excel(w,index=False,sheet_name='data')
print(df.describe().round(2).T[['mean','std','min','max']])
