import pandas as pd, numpy as np, statsmodels.api as sm
from scipy import stats
raw=pd.read_csv('../../diabetes_cleaning/code_posts/diabetes.csv')
print('N',len(raw),'diabetic',raw.Outcome.sum())
d=raw.copy()
for c in ['Glucose','BloodPressure','SkinThickness','Insulin','BMI']:
    print(c,'zeros',(d[c]==0).sum()); d.loc[d[c]==0,c]=np.nan
X=['Glucose','BMI','Age','Pregnancies','DiabetesPedigreeFunction','BloodPressure']
def fit(df,X,label):
    m=df[X+['Outcome']].dropna(); y=m.Outcome; Xc=sm.add_constant(m[X])
    r=sm.Logit(y,Xc).fit(disp=0)
    n=len(m); ll0=r.llnull; ll=r.llf
    m2=-2*ll; cs=1-np.exp(2*(ll0-ll)/n); nag=cs/(1-np.exp(2*ll0/n))
    lr=2*(ll-ll0); df_=len(X)
    print(f'\n== {label} n={n} events={int(y.sum())} ({y.mean()*100:.1f}%)')
    print(f'-2LL={m2:.3f} CoxSnell={cs:.3f} Nagelkerke={nag:.3f} Omnibus chi2={lr:.3f} df={df_} p={stats.chi2.sf(lr,df_):.3g} null -2LL={-2*ll0:.3f}')
    ci=r.conf_int()
    for v in ['const']+X:
        b=r.params[v];se=r.bse[v];w=(b/se)**2;p=stats.chi2.sf(w,1)
        print(f'{v:26s} B={b:8.3f} SE={se:.3f} Wald={w:7.3f} p={p:.4f} ExpB={np.exp(b):.3f} CI=({np.exp(ci.loc[v,0]):.3f},{np.exp(ci.loc[v,1]):.3f})')
    pr=r.predict(Xc); pred=(pr>=.5).astype(int)
    tn=((pred==0)&(y==0)).sum();fp=((pred==1)&(y==0)).sum();fn=((pred==0)&(y==1)).sum();tp=((pred==1)&(y==1)).sum()
    print(f'Class: obs0 -> pred0 {tn} pred1 {fp} ({tn/(tn+fp)*100:.1f}%) | obs1 -> pred0 {fn} pred1 {tp} ({tp/(tp+fn)*100:.1f}%) | overall {(tn+tp)/n*100:.1f}% | block0 {max(y.mean(),1-y.mean())*100:.1f}%')
    # Hosmer-Lemeshow (deciles, SPSS-like grouping by sorted prob into 10 groups)
    df2=pd.DataFrame({'p':pr,'y':y}).sort_values('p').reset_index(drop=True)
    df2['g']=pd.qcut(df2.p.rank(method='first'),10,labels=False)
    hl=0
    for g,gr in df2.groupby('g'):
        o1=gr.y.sum();e1=gr.p.sum();o0=len(gr)-o1;e0=len(gr)-e1
        hl+=(o1-e1)**2/e1+(o0-e0)**2/e0
    print(f'HL chi2={hl:.3f} df=8 p={stats.chi2.sf(hl,8):.3f}')
    return r,m
r,m=fit(d,X,'cleaned 6 predictors')
r1,_=fit(d,['Glucose'],'glucose only')
print('glucose per 10:',np.exp(10*r1.params['Glucose']), np.exp(10*r.params['Glucose']), 'BMI per 5', np.exp(5*r.params['BMI']))
rr,_=fit(raw,X,'RAW zeros kept')
fit(d,X+['Insulin','SkinThickness'],'with insulin+skin')
# VIF
from statsmodels.stats.outliers_influence import variance_inflation_factor as vif
Xc=sm.add_constant(m[X]); print({X[i]:round(vif(Xc.values,i+1),2) for i in range(len(X))})
print(m.groupby('Outcome')[['Glucose','BMI','Age']].agg(['mean','std']).round(1))
print('\n=== extras')
y=m.Outcome; pr=r.predict(sm.add_constant(m[X]))
for c in [.5,.4,.3]:
    p=(pr>=c); tp=(p&(y==1)).sum(); fn=((~p)&(y==1)).sum(); tn=((~p)&(y==0)).sum(); fp=(p&(y==0)).sum()
    print(f'cut {c}: sens {tp/(tp+fn)*100:.1f} ({tp}/{tp+fn}) spec {tn/(tn+fp)*100:.1f} ({tn}/{tn+fp}) overall {(tp+tn)/len(y)*100:.1f} missed {fn}')
# AUC (Mann-Whitney)
from scipy.stats import mannwhitneyu
U=mannwhitneyu(pr[y==1],pr[y==0]).statistic; auc=U/((y==1).sum()*(y==0).sum()); print('AUC',round(auc,3))
# AUC SE (Hanley-McNeil) & CI
n1=(y==1).sum();n0=(y==0).sum();q1=auc/(2-auc);q2=2*auc**2/(1+auc)
se=np.sqrt((auc*(1-auc)+(n1-1)*(q1-auc**2)+(n0-1)*(q2-auc**2))/(n1*n0));print('AUC CI',round(auc-1.96*se,3),round(auc+1.96*se,3))
print('excluded',768-len(m))
z=(y-pr)/np.sqrt(pr*(1-pr)); print('|zresid|>3:',(abs(z)>3).sum(), '>2.5',(abs(z)>2.5).sum())
print('pred mean prob',pr.mean())
