import numpy as np, pandas as pd, json
from scipy import stats
import statsmodels.api as sm, statsmodels.formula.api as smf
from statsmodels.stats.multicomp import pairwise_tukeyhsd
from statsmodels.stats.outliers_influence import variance_inflation_factor
df=pd.read_csv('diabetes_programme.csv'); R={}
df['change']=df.hba1c_pre-df.hba1c_post
df['controlled']=(df.hba1c_post<7).astype(int)
g0=df[df.group==0]; g1=df[df.group==1]
# normality
for nm,d in [('change_g0',g0.change),('change_g1',g1.change),('adh_g0',g0.adherence_days),('adh_g1',g1.adherence_days),('change_all',df.change)]:
    w,p=stats.shapiro(d); R['sw_'+nm]=(round(w,3),round(p,3)); R['skew_'+nm]=round(stats.skew(d,bias=False),2)
# paired t (programme group)
t,p=stats.ttest_rel(g1.hba1c_pre,g1.hba1c_post); d=g1.change.mean()/g1.change.std(ddof=1)
R['paired']=dict(n=len(g1),pre_m=round(g1.hba1c_pre.mean(),2),pre_sd=round(g1.hba1c_pre.std(),2),post_m=round(g1.hba1c_post.mean(),2),post_sd=round(g1.hba1c_post.std(),2),
  diff=round(g1.change.mean(),2),diff_sd=round(g1.change.std(),2),t=round(t,2),df=len(g1)-1,p=p,d=round(d,2),
  ci=[round(x,2) for x in stats.t.interval(.95,len(g1)-1,loc=g1.change.mean(),scale=stats.sem(g1.change))],corr=round(np.corrcoef(g1.hba1c_pre,g1.hba1c_post)[0,1],3))
# independent t on change
lev=stats.levene(g0.change,g1.change,center='mean')
t,p=stats.ttest_ind(g1.change,g0.change)
sp=np.sqrt(((len(g0)-1)*g0.change.var()+(len(g1)-1)*g1.change.var())/(len(df)-2))
R['indep']=dict(n0=len(g0),n1=len(g1),m0=round(g0.change.mean(),2),sd0=round(g0.change.std(),2),m1=round(g1.change.mean(),2),sd1=round(g1.change.std(),2),
  levF=round(lev.statistic,2),levp=round(lev.pvalue,3),t=round(t,2),df=len(df)-2,p=p,d=round((g1.change.mean()-g0.change.mean())/sp,2),
  md=round(g1.change.mean()-g0.change.mean(),2),
  ci=[round(x,2) for x in (g1.change.mean()-g0.change.mean()+np.array([-1,1])*stats.t.ppf(.975,len(df)-2)*sp*np.sqrt(1/len(g0)+1/len(g1)))])
# one-way anova change by clinic
groups=[df[df.clinic==c].change for c in [1,2,3]]
F,p=stats.f_oneway(*groups); lev=stats.levene(*groups,center='mean')
ssb=sum(len(g)*(g.mean()-df.change.mean())**2 for g in groups); sst=((df.change-df.change.mean())**2).sum()
R['anova']=dict(ns=[len(g) for g in groups],ms=[round(g.mean(),2) for g in groups],sds=[round(g.std(),2) for g in groups],F=round(F,2),df1=2,df2=len(df)-3,p=p,eta2=round(ssb/sst,3),levF=round(lev.statistic,2),levp=round(lev.pvalue,3),
  ssb=round(ssb,2),ssw=round(sst-ssb,2),sst=round(sst,2))
tk=pairwise_tukeyhsd(df.change,df.clinic.map({1:'North',2:'Central',3:'South'}))
R['tukey']=[[str(r[0]),str(r[1]),round(float(r[2]),2),round(float(r[3]),3)] for r in tk._results_table.data[1:]]
# chi-square group x controlled
ct=pd.crosstab(df.group,df.controlled); chi,p,dof,exp=stats.chi2_contingency(ct,correction=False)
R['chi']=dict(table=ct.values.tolist(),chi=round(chi,2),df=dof,p=p,V=round(np.sqrt(chi/len(df)),2),pct=[round(100*ct.loc[g,1]/ct.loc[g].sum(),1) for g in [0,1]],minexp=round(exp.min(),1))
# mann whitney adherence by group
u,p=stats.mannwhitneyu(g1.adherence_days,g0.adherence_days,alternative='two-sided')
z=stats.norm.isf(p/2); R['mw']=dict(md0=float(g0.adherence_days.median()),md1=float(g1.adherence_days.median()),U=float(min(u,len(g0)*len(g1)-u)),p=p,z=round(z,2),r=round(z/np.sqrt(len(df)),2),
  mr0=round(stats.rankdata(df.adherence_days)[df.group==0].mean(),2),mr1=round(stats.rankdata(df.adherence_days)[df.group==1].mean(),2))
# kruskal adherence by clinic
H,p=stats.kruskal(*[df[df.clinic==c].adherence_days for c in [1,2,3]]); R['kw']=dict(H=round(H,2),p=p)
# wilcoxon pre-post in programme group
w,p=stats.wilcoxon(g1.hba1c_pre,g1.hba1c_post); R['wil']=dict(W=float(w),p=p)
# reliability
items=['sat1','sat2','sat3','sat4','sat5']
def alpha(X):
    X=np.asarray(X,float); k=X.shape[1]; return k/(k-1)*(1-X.var(0,ddof=1).sum()/X.sum(1).var(ddof=1))
R['alpha_raw']=round(alpha(df[items]),3)
df['sat3r']=6-df.sat3; it2=['sat1','sat2','sat3r','sat4','sat5']
R['alpha_fixed']=round(alpha(df[it2]),3)
tot=df[it2].sum(1); itc=[]
for c in it2:
    rest=tot-df[c]; itc.append([c,round(df[c].mean(),2),round(np.corrcoef(df[c],rest)[0,1],3),round(alpha(df[[x for x in it2 if x!=c]]),3)])
R['itemtotal']=itc
itc_raw=[]; tot0=df[items].sum(1)
for c in items:
    itc_raw.append([c,round(np.corrcoef(df[c],tot0-df[c])[0,1],3),round(alpha(df[[x for x in items if x!=c]]),3)])
R['itemtotal_raw']=itc_raw
df['satisfaction']=df[it2].mean(1)
R['sat_mean']=[round(df.satisfaction.mean(),2),round(df.satisfaction.std(),2)]
# validity: item with total (incl item) pearson
R['item_total_incl']=[[c,round(stats.pearsonr(df[c],tot)[0],3),stats.pearsonr(df[c],tot)[1]] for c in it2]
# simple regression change ~ adherence
m1=smf.ols('change ~ adherence_days',df).fit()
R['simple']=dict(b0=round(m1.params.iloc[0],3),b1=round(m1.params.iloc[1],3),se1=round(m1.bse.iloc[1],3),t=round(m1.tvalues.iloc[1],2),p=m1.pvalues.iloc[1],R2=round(m1.rsquared,3),F=round(m1.fvalue,2),r=round(np.sqrt(m1.rsquared),3))
# multiple regression post ~ pre + group + adherence + age
m2=smf.ols('hba1c_post ~ hba1c_pre + group + adherence_days + age',df).fit()
zdf=df[['hba1c_post','hba1c_pre','group','adherence_days','age']].apply(lambda s:(s-s.mean())/s.std())
mz=smf.ols('hba1c_post ~ hba1c_pre + group + adherence_days + age',zdf).fit()
X=sm.add_constant(df[['hba1c_pre','group','adherence_days','age']])
vif={X.columns[i]:round(variance_inflation_factor(X.values,i),2) for i in range(1,X.shape[1])}
R['multi']=dict(R2=round(m2.rsquared,3),adjR2=round(m2.rsquared_adj,3),F=round(m2.fvalue,2),df1=int(m2.df_model),df2=int(m2.df_resid),p=m2.f_pvalue,
  coefs=[[k,round(m2.params[k],3),round(m2.bse[k],3),round(mz.params.get(k,np.nan),3) if k!='Intercept' else None,round(m2.tvalues[k],2),m2.pvalues[k],vif.get(k)] for k in m2.params.index],
  dw=round(sm.stats.durbin_watson(m2.resid),2),sw_res=[round(x,3) for x in stats.shapiro(m2.resid)])
# descriptives sample
R['desc']=dict(n=len(df),female=int((df.gender==2).sum()),age=[round(df.age.mean(),1),round(df.age.std(),1)],clinic=[int((df.clinic==c).sum()) for c in [1,2,3]])
json.dump(R,open('stats.json','w'),indent=1,default=float)
print(json.dumps(R,indent=1,default=lambda x: float(x))[:6000])
