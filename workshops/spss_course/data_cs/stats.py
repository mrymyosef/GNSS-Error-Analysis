import numpy as np, pandas as pd, json, warnings; warnings.filterwarnings('ignore')
from scipy import stats
import statsmodels.api as sm, statsmodels.formula.api as smf
from statsmodels.stats.multicomp import pairwise_tukeyhsd
from statsmodels.stats.outliers_influence import variance_inflation_factor
df=pd.read_csv('community_survey.csv'); R={}
def alpha(X):
    X=np.asarray(X,float); k=X.shape[1]; return k/(k-1)*(1-X.var(0,ddof=1).sum()/X.sum(1).var(ddof=1))
fs=['fs1','fs2','fs3','fs4','fs5']; wb=['wb1','wb2','wb3','wb4','wb5']
df['fs4r']=6-df.fs4; fsr=['fs1','fs2','fs3','fs4r','fs5']
df['stress']=df[fsr].mean(axis=1); df['wellbeing']=df[wb].mean(axis=1); df['know_gain']=df.know_post-df.know_pre
R['alpha_fs_raw']=round(alpha(df[fs]),3); R['alpha_fs']=round(alpha(df[fsr]),3); R['alpha_wb']=round(alpha(df[wb]),3)
tot=df[fsr].sum(axis=1)
R['itc_fs']=[[c,round(np.corrcoef(df[c],tot-df[c])[0,1],2),round(alpha(df[[x for x in fsr if x!=c]]),2)] for c in fsr]
R['itc_fs4_raw']=round(np.corrcoef(df.fs4,df[fs].sum(axis=1)-df.fs4)[0,1],2)
R['valid_fs']=[[c,round(stats.pearsonr(df[c],tot)[0],2)] for c in fsr]
R['scores']=dict(stress=[round(df.stress.mean(),2),round(df.stress.std(),2)],wellbeing=[round(df.wellbeing.mean(),2),round(df.wellbeing.std(),2)])
# descriptives
R['desc']=dict(n=len(df),female=int((df.gender==2).sum()),age=[round(df.age.mean(),1),round(df.age.std(),1)],
 income=dict(mean=round(df.income.mean()),median=round(df.income.median()),sd=round(df.income.std()),skew=round(stats.skew(df.income,bias=False),2),min=df.income.min(),max=df.income.max()),
 educ=df.education.value_counts().sort_index().tolist(),sector=df.sector.value_counts().sort_index().tolist(),region=df.region.value_counts().sort_index().tolist(),employ=df.employment.value_counts().sort_index().tolist())
# normality
for nm,s in [('gain_w0',df[df.workshop==0].know_gain),('gain_w1',df[df.workshop==1].know_gain),('income',df.income),('wellbeing',df.wellbeing),('savings',df.savings_pct)]:
    w,p=stats.shapiro(s); R['sw_'+nm]=[round(w,3),round(p,3),round(stats.skew(s,bias=False),2)]
# paired: workshop attendees
g=df[df.workshop==1]; t,p=stats.ttest_rel(g.know_post,g.know_pre); d=g.know_gain.mean()/g.know_gain.std()
ci=stats.t.interval(.95,len(g)-1,loc=g.know_gain.mean(),scale=stats.sem(g.know_gain))
R['paired']=dict(n=len(g),pre=[round(g.know_pre.mean(),2),round(g.know_pre.std(),2)],post=[round(g.know_post.mean(),2),round(g.know_post.std(),2)],diff=[round(g.know_gain.mean(),2),round(g.know_gain.std(),2)],t=round(t,2),df=len(g)-1,p=p,d=round(d,2),ci=[round(ci[0],2),round(ci[1],2)])
# independent: gain by workshop
a=df[df.workshop==0].know_gain; b=df[df.workshop==1].know_gain
lev=stats.levene(a,b,center='mean'); t,p=stats.ttest_ind(b,a); tw=stats.ttest_ind(b,a,equal_var=False)
va,vb=a.var()/len(a),b.var()/len(b); dfw=(va+vb)**2/(va**2/(len(a)-1)+vb**2/(len(b)-1))
sp=np.sqrt(((len(a)-1)*a.var()+(len(b)-1)*b.var())/(len(df)-2)); md=b.mean()-a.mean(); se=sp*np.sqrt(1/len(a)+1/len(b)); tc=stats.t.ppf(.975,len(df)-2)
R['indep']=dict(n=[len(a),len(b)],m=[round(a.mean(),2),round(b.mean(),2)],sd=[round(a.std(),2),round(b.std(),2)],lev=[round(lev.statistic,2),round(lev.pvalue,3)],t=round(t,2),df=len(df)-2,p=p,d=round(md/sp,2),md=round(md,2),ci=[round(md-tc*se,2),round(md+tc*se,2)],welch=[round(tw.statistic,2),round(dfw,2),tw.pvalue])
# anova wellbeing by employment
grp=[df[df.employment==k].wellbeing for k in [1,2,3,4]]
F,p=stats.f_oneway(*grp); lev=stats.levene(*grp,center='mean'); ssb=sum(len(x)*(x.mean()-df.wellbeing.mean())**2 for x in grp); sst=((df.wellbeing-df.wellbeing.mean())**2).sum()
R['anova']=dict(ns=[len(x) for x in grp],m=[round(x.mean(),2) for x in grp],sd=[round(x.std(),2) for x in grp],F=round(F,2),df=[3,len(df)-4],p=p,eta2=round(ssb/sst,3),lev=[round(lev.statistic,2),round(lev.pvalue,3)],ss=[round(ssb,2),round(sst-ssb,2),round(sst,2)])
w=stats.f_oneway  # welch not needed
tk=pairwise_tukeyhsd(df.wellbeing,df.employment.map({1:'Government',2:'Private',3:'Self-employed',4:'Not employed'}))
R['tukey']=[[str(r[0]),str(r[1]),round(float(r[2]),2),round(float(r[3]),3)] for r in tk._results_table.data[1:]]
# mann-whitney income by gender
m=df[df.gender==1].income; f=df[df.gender==2].income; u,p=stats.mannwhitneyu(f,m); z=stats.norm.isf(p/2); rk=stats.rankdata(df.income)
R['mw']=dict(md=[float(m.median()),float(f.median())],mr=[round(rk[df.gender==1].mean(),2),round(rk[df.gender==2].mean(),2)],U=float(min(u,len(m)*len(f)-u)),z=round(z,2),p=p,r=round(z/np.sqrt(len(df)),2),n=[len(m),len(f)])
# kruskal savings by sector
H,p=stats.kruskal(*[df[df.sector==k].savings_pct for k in [1,2,3,4,5]]); R['kw']=dict(H=round(H,2),p=p,md=[float(df[df.sector==k].savings_pct.median()) for k in [1,2,3,4,5]])
# wilcoxon
w,p=stats.wilcoxon(g.know_post,g.know_pre); R['wil']=dict(W=float(w),p=p)
# chi-square debt x chronic ; smoker x gender
for nm,(r1,c1) in {'chi_debt_chronic':('has_debt','chronic'),'chi_smoke_gender':('gender','smoker')}.items():
    ct=pd.crosstab(df[r1],df[c1]); chi,p,dof,ex=stats.chi2_contingency(ct,correction=False)
    R[nm]=dict(table=ct.values.tolist(),chi=round(chi,2),df=int(dof),p=p,V=round(np.sqrt(chi/len(df)),2),minexp=round(ex.min(),1),pct=[round(100*ct.iloc[i,1]/ct.iloc[i].sum(),1) for i in range(2)])
# correlations
for nm,(x,y) in {'r_act_bmi':('activity_days','bmi'),'r_sleep_wb':('sleep_hours','wellbeing'),'r_stress_wb':('stress','wellbeing'),'r_income_stress':('income','stress')}.items():
    r,p=stats.pearsonr(df[x],df[y]); rho,ps=stats.spearmanr(df[x],df[y]); R[nm]=dict(r=round(r,2),p=p,rho=round(rho,2),ps=ps)
# simple regression wellbeing ~ stress
m1=smf.ols('wellbeing ~ stress',df).fit(); R['simple']=dict(b0=round(m1.params.iloc[0],3),b1=round(m1.params.iloc[1],3),se=round(m1.bse.iloc[1],3),t=round(m1.tvalues.iloc[1],2),p=m1.pvalues.iloc[1],R2=round(m1.rsquared,3),F=round(m1.fvalue,2))
# multiple
fml='wellbeing ~ stress + activity_days + sleep_hours + chronic + age'
m2=smf.ols(fml,df).fit(); cols=['stress','activity_days','sleep_hours','chronic','age']
z=df[['wellbeing']+cols].apply(lambda s:(s-s.mean())/s.std()); mz=smf.ols(fml,z).fit()
X=sm.add_constant(df[cols]); vif={c:round(variance_inflation_factor(X.values,i+1),2) for i,c in enumerate(cols)}
R['multi']=dict(R2=round(m2.rsquared,3),adj=round(m2.rsquared_adj,3),F=round(m2.fvalue,2),df=[int(m2.df_model),int(m2.df_resid)],p=m2.f_pvalue,dw=round(sm.stats.durbin_watson(m2.resid),2),sw=[round(x,3) for x in stats.shapiro(m2.resid)],
 coefs=[[k,round(m2.params[k],3),round(m2.bse[k],3),(round(mz.params[k],2) if k!='Intercept' else None),round(m2.tvalues[k],2),m2.pvalues[k],vif.get(k)] for k in m2.params.index])
json.dump(R,open('stats.json','w'),indent=1,default=float)
import pprint; pprint.pprint(R,width=180,compact=True)
