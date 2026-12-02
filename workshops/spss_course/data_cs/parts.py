import numpy as np, pandas as pd, pyreadstat, json
rng=np.random.default_rng(7); df=pd.read_csv('community_survey.csv'); K={}
import os; os.makedirs('out',exist_ok=True)
# P1: profile of first 120 respondents, numeric codes, no labels
p1=df.loc[:119,['id','gender','age','marital','education','sector','employment','household_size','income']]
p1.to_excel('out/p1_survey_profile.xlsx',index=False)
K['p1']=dict(n=len(p1),age=[round(p1.age.mean(),2),round(p1.age.median(),1),round(p1.age.std(),2)],income=[round(p1.income.mean(),1),float(p1.income.median()),round(p1.income.std(),1)],
 female=int((p1.gender==2).sum()),educ=p1.education.value_counts().sort_index().to_dict(),sector=p1.sector.value_counts().sort_index().to_dict(),hh_mode=int(p1.household_size.mode()[0]))
# P2: raw messy version
raw=df.copy()
miss_inc=rng.choice(raw.index,12,replace=False); raw.loc[miss_inc,'income']=999
miss_sleep=rng.choice(raw.index,15,replace=False); raw.loc[miss_sleep,'sleep_hours']=np.nan
age_typo=rng.choice(raw.index,3,replace=False); orig_age=raw.loc[age_typo,'age'].tolist(); raw.loc[age_typo,'age']=raw.loc[age_typo,'age']*10
bmi0=rng.choice(raw.index,5,replace=False); raw.loc[bmi0,'bmi']=0
lik6=rng.choice(raw.index,4,replace=False); raw.loc[lik6,'fs2']=6
dups=raw.loc[rng.choice(raw.index,6,replace=False)]
raw=pd.concat([raw,dups]).sort_values('id').reset_index(drop=True)
raw.to_excel('out/p2_survey_raw.xlsx',index=False)
K['p2']=dict(rows=len(raw),dup_ids=sorted(dups.id.tolist()),income_999=sorted((df.loc[miss_inc,'id']).tolist()),sleep_blank=len(miss_sleep),
  age_typos=[[int(df.loc[i,'id']),int(df.loc[i,'age']*10),int(df.loc[i,'age'])] for i in age_typo],bmi_zero=sorted(df.loc[bmi0,'id'].tolist()),fs2_six=sorted(df.loc[lik6,'id'].tolist()),
  income_max_real=float(df.income.max()))
# P3: split files
dem=['id','region','gender','age','marital','education','sector','employment','household_size','income','expenses','savings_pct','has_debt']
df[df.region.isin([1,2])][dem].to_excel('out/p3_regions_capital_north.xlsx',index=False)
df[df.region.isin([3,4])][dem].to_excel('out/p3_regions_south_interior.xlsx',index=False)
df[['id','bmi','chronic','activity_days','sleep_hours','smoker']].sample(frac=1,random_state=3).to_excel('out/p3_health_file.xlsx',index=False)
df[['id','workshop','know_pre','know_post']].to_excel('out/p3_knowledge_wide.xlsx',index=False)
K['p3']=dict(a=int(df.region.isin([1,2]).sum()),b=int(df.region.isin([3,4]).sum()),gain_by_workshop=[round((df.know_post-df.know_pre)[df.workshop==k].mean(),2) for k in [0,1]],
  income_groups=pd.cut(df.income,[0,999,1999,2999,1e9],labels=['<1000','1000-1999','2000-2999','3000+']).value_counts().sort_index().to_dict())
json.dump(K,open('keys_p1_p3.json','w'),indent=1,default=str); print(json.dumps(K,indent=1,default=str))
