# Independent base-R validation workflow. NOT executed in the authoring runtime.
# From extracted package root: Rscript code/03_validate_in_R.R
# Optional raw validation: Rscript code/03_validate_in_R.R '/path/to/Trauma and mental ds Worksheet 7a.sav'
args <- commandArgs(trailingOnly=TRUE)
D <- read.csv('validation/analysis_input_reconstructed.csv',check.names=FALSE)
dir.create('R_validation',showWarnings=FALSE)
W <- function(x,n) write.csv(x,file.path('R_validation',paste0(n,'.csv')),row.names=FALSE,na='')
stopifnot(nrow(D)==168,all(table(D$case)==84),all(table(D$pair,D$case)==1))
keys <- c('PA','EA','SA','PN','EN'); labs <- c('Physical abuse','Emotional abuse','Sexual abuse','Physical neglect','Emotional neglect'); cuts <- c(9,12,8,9,14)
idx <- list(c(9,11,12,15,17),c(3,8,14,18,25),c(20,21,23,24,27),c(1,2,4,6,26),c(5,7,13,19,28))
# Source SAV audit; original file is never overwritten. Also accept coded workbook with readxl installed.
if(length(args)) {
 if(grepl('\\.xlsx$',args[1],ignore.case=TRUE)) {
  if(!requireNamespace('readxl',quietly=TRUE)) stop('Install readxl for Excel or supply original SAV')
  raw <- as.data.frame(readxl::read_excel(args[1],sheet='Source_codes'))
 } else raw <- foreign::read.spss(args[1],to.data.frame=TRUE,use.value.labels=FALSE)
 stopifnot(nrow(raw)==168,!anyDuplicated(raw$SerialNumber))
 pair <- match(raw$Matching_ID,sort(unique(raw$Matching_ID))); pos <- match(paste(D$pair,D$case),paste(pair,raw$CaseControlReversed)); stopifnot(!anyNA(pos)); raw <- raw[pos,]
 a <- as.matrix(raw[,match('Hunger',names(raw)):match('Family_support',names(raw))])+1
 rev <- c(2,5,7,13,19,26,28); a[,rev] <- 6-a[,rev]
 scores <- sapply(idx,function(k)rowSums(a[,k,drop=FALSE])); flags <- sweep(scores,2,cuts,`>=`)
 stopifnot(all(scores==as.matrix(D[paste0(keys,'_score')])),all(flags==as.matrix(D[keys])),all(flags==as.matrix(raw[c('PhysicalAbus','EmotionAbus','SexAbuse','NeglectPhy','NeglectEmo')])),all(D$age==raw$Age),all(D$female==as.integer(raw$Gender)))
 hh <- as.integer(cut(raw$HouseholdNos,c(-Inf,5,10,Inf)))-1;hh[raw$HouseholdNos==0]<-NA
 factors <- data.frame(family_structure=as.integer(raw$Family_Type>0),household_size=hh,domestic_work=raw$House_help,special_needs=raw$Special_needs_child,caregiver_trauma=raw$Abused_parents,parent_substance=raw$Parents_subst_abuse,religiosity=as.integer(raw$Religious_family>=2),possession_belief=raw$Evil_spirit_children,discipline=raw$Unfair_discipline,monitoring=raw$Parental_monitoring,household_poverty=as.integer(raw$Poverty<2),community_support=as.integer(cut(raw$Community_support,c(-Inf,1,2,Inf)))-1,community_crime=raw$Crime_community,community_poverty=raw$Poor_community)
 stopifnot(isTRUE(all.equal(as.matrix(factors),as.matrix(D[names(factors)]),check.attributes=FALSE)))
 alpha <- function(x) ncol(x)/(ncol(x)-1)*(1-sum(apply(x,2,var))/var(rowSums(x)))
 set.seed(20261206); rr <- list()
 for(i in seq_along(keys)) for(g in c('All','Controls','Cases')) {
  x <- a[if(g=='All') rep(TRUE,nrow(D)) else D$case==as.integer(g=='Cases'),idx[[i]],drop=FALSE]
  z <- replicate(1000,alpha(x[sample.int(nrow(x),replace=TRUE),,drop=FALSE])); rr[[length(rr)+1]] <- data.frame(domain=labs[i],clinic=g,n=nrow(x),alpha=alpha(x),bootstrap_low=quantile(z,.025,na.rm=TRUE),bootstrap_high=quantile(z,.975,na.rm=TRUE))
 }
 W(do.call(rbind,rr),'S_CTQ_reliability');cat('Original source CTQ and 14 factor codes agree with reconstructed input.\n')
} else cat('Running on reconstructed CSV only; original item-level validation skipped.\n')
stopifnot(all(D$burden==rowSums(D[keys])),all(D$any==as.integer(D$burden>0)),sum(D$any)==144)
D$age10 <- (D$age-35)/10; D$score10 <- (D$total_score-25)/10
# Jeffreys penalty logistic model. Target index 1-based. Full-information determinant is retained in profile fits.
fitF <- function(y,X,target,profile=FALSE) {
 X <- as.matrix(X); n <- nrow(X); p <- ncol(X); if(qr(X)$rank<p) stop('Rank-deficient model')
 calc <- function(b,grad=FALSE) {
  eta <- drop(X%*%b); mu <- plogis(eta); w <- pmax(mu*(1-mu),1e-15); I <- crossprod(X,X*w)
  if(grad) { h <- w*rowSums((X%*%solve(I))*X);return(-drop(crossprod(X,y-mu+h*(.5-mu)))) }
  ll <- sum(y*eta - (pmax(eta,0)+log1p(exp(-abs(eta)))))+.5*as.numeric(determinant(I,logarithm=TRUE)$modulus); -ll
 }
 o <- optim(rep(0,p),calc,gr=function(b)calc(b,TRUE),method='BFGS',control=list(reltol=1e-13,maxit=1000)); b <- o$par
 mu <- plogis(drop(X%*%b)); se <- sqrt(solve(crossprod(X,X*(mu*(1-mu))))[target,target]); est <- b[target];lo <- est-qnorm(.975)*se;hi <- est+qnorm(.975)*se;pv <- 2*pnorm(-abs(est/se));method <- 'Firth; Wald CI/p'
 if(profile){
  dev <- function(v){
   if(p==1)return(2*(calc(v)-o$value))
   add <- function(z){a<-numeric(p);a[target]<-v;a[-target]<-z;a}
   z <- optim(b[-target],function(z)calc(add(z)),gr=function(z)calc(add(z),TRUE)[-target],method='BFGS',control=list(reltol=1e-12,maxit=1000));2*(z$value-o$value)
  }
  f <- function(v)dev(v)-qchisq(.95,1);lo<-uniroot(f,c(est-25,est),tol=1e-7)$root;hi<-uniroot(f,c(est,est+25),tol=1e-7)$root;pv<-pchisq(dev(0),1,lower.tail=FALSE);method<-'Firth; penalised profile CI/LR p'
 }
 data.frame(n=n,OR=exp(est),low95=exp(lo),high95=exp(hi),p=pv,method=method,gradient_max=max(abs(calc(b,TRUE))),convergence=o$convergence)
}
F <- function(d,y,x,adj=character(),profile=FALSE,matched=FALSE) {
 d<-d[complete.cases(d[,c(y,x,adj),drop=FALSE]),]; X<-as.matrix(d[,c(x,adj),drop=FALSE]);if(!matched)X<-cbind(1,X);fitF(d[[y]],X,if(matched)1 else 2,profile)
}
ML <- function(d,y,x,adj=character()) {
 fit <- glm(reformulate(c(x,adj),y),data=d,family=binomial());b<-coef(fit)[x];s<-sqrt(vcov(fit)[x,x]);data.frame(n=nobs(fit),OR=unname(exp(b)),low95=unname(exp(b-qnorm(.975)*s)),high95=unname(exp(b+qnorm(.975)*s)),p=unname(2*pnorm(-abs(b/s))),method='ML; Wald CI/p',gradient_max=NA,convergence=if(fit$converged)0 else 1)
}
wilson <- function(n,N){if(!N)return(c(NA,NA));z<-qnorm(.975);p<-n/N;m<-(p+z^2/2/N)/(1+z^2/N);r<-z*sqrt(p*(1-p)/N+z^2/(4*N^2))/(1+z^2/N);c(max(0,m-r),min(1,m+r))}
res<-list();pairs<-list();counts<-list();bur<-list();sev<-list();sens<-list()
for(g in 0:1){d<-D[D$case==g,];for(i in seq_along(c('any',keys))){k<-c('any',keys)[i];l<-c('Any trauma',labs)[i];n<-sum(d[[k]]);z<-wilson(n,nrow(d));s<-d[[if(k=='any')'total_score' else paste0(k,'_score')]];counts[[length(counts)+1]]<-data.frame(case=g,domain=l,n=n,N=nrow(d),proportion=n/nrow(d),low95=z[1],high95=z[2],median_score=median(s),q25=quantile(s,.25),q75=quantile(s,.75));if(k!='any')for(j in 0:3)sev[[length(sev)+1]]<-data.frame(case=g,domain=l,grade=j,n=sum(d[[paste0(k,'_grade')]]==j),N=nrow(d))};for(j in 0:5){n<-sum(d$burden==j);z<-wilson(n,nrow(d));bur[[length(bur)+1]]<-data.frame(case=g,burden=j,n=n,N=nrow(d),proportion=n/nrow(d),low95=z[1],high95=z[2])}}
W(do.call(rbind,counts),'P1_T2_domain_summary');W(do.call(rbind,bur),'P1_T4_burden_counts');W(do.call(rbind,sev),'P1_S_severity')
a<-D[D$case==1,];a<-a[order(a$pair),];b<-D[D$case==0,];b<-b[order(b$pair),];stopifnot(all(a$pair==b$pair))
for(i in seq_along(c('any',keys,'burden','score10'))){
 k<-c('any',keys,'burden','score10')[i];l<-c('Any trauma',labs,'Per additional domain','Per 10 points total CTQ score')[i]
 diff<-data.frame(y=1,x=a[[k]]-b[[k]],age=a$age10-b$age10)
 z<-rbind(ML(D,'case',k),ML(D,'case',k,c('age10','female')),F(D,'case',k,c('age10','female'),k=='any'),F(diff,'y','x','age',k=='any',TRUE));res[[i]]<-cbind(domain=l,model=c('Crude ML','Age/sex adjusted ML','Age/sex adjusted Firth','Recorded-pair Firth + residual age'),z)
 if(i<=6){t<-table(factor(a[[k]],levels=0:1),factor(b[[k]],levels=0:1));u<-t[2,1];v<-t[1,2];bt<-binom.test(u,u+v);odds<-function(p)p/(1-p);pairs[[i]]<-data.frame(domain=l,both_below=t[1,1],case_only=u,control_only=v,both_positive=t[2,2],matched_OR=u/v,low95=odds(bt$conf.int[1]),high95=odds(bt$conf.int[2]),exact_p=bt$p.value)}
}
z<-do.call(rbind,res);z$BH_five_secondary_domains<-NA_real_;for(model in unique(z$model)){sel<-z$domain%in%labs&z$model==model;z$BH_five_secondary_domains[sel]<-p.adjust(z$p[sel],'BH')};W(z,'P1_T3_regression');W(do.call(rbind,pairs),'P1_S_recorded_pairs')
catg<-cut(D$burden,c(-1,0,1,3,5),labels=c('0','1','2–3','4–5'));X<-model.matrix(~catg+age10+female,D);bm<-do.call(rbind,lapply(2:4,function(j)cbind(burden_category=levels(catg)[j],category_n=sum(catg==levels(catg)[j]),fitF(D$case,X,j,TRUE)))); W(bm,'P1_T4_burden_models')
for(i in 1:4){d<-switch(i,D,D[!(D$case==0&D$prior==1),],D[!is.na(D$denial)&D$denial==0,],D);adj<-if(i==4)c('age10','female','income','prior','stress','alcohol','drug') else c('age10','female');sens[[i]]<-cbind(analysis=c('All age/sex','Exclude 6 controls with past illness','Complete denial score and zero','Adult covariate sensitivity (not causal)')[i],F(d,'case','any',adj,TRUE))};W(do.call(rbind,sens),'P1_S_sensitivity')
# Factor labels and order from executed reference table, not model estimates.
ref<-read.csv('tables/P2_T2_T3_factor_proportions.csv');ref<-ref[ref$clinic=='Pooled',];p2<-list();assoc<-list();dom<-list();s2<-list()
for(k in unique(ref$factor)){
 f<-ref[ref$factor==k,];l<-f$label[1];lv<-f$category;stopifnot(f$category_code==seq_along(lv)-1)
 for(j in seq_along(lv)){
  for(g in c('Pooled','Controls','Cases')){d<-D[!is.na(D[[k]])&D[[k]]==j-1 & if(g=='Pooled') TRUE else D$case==as.integer(g=='Cases'),];N<-nrow(d);n<-sum(d$any);z<-wilson(n,N);p2[[length(p2)+1]]<-data.frame(factor=k,label=l,category=lv[j],category_code=j-1,clinic=g,met=n,N=N,below=N-n,proportion=n/N,low95=z[1],high95=z[2])}
  if(j==1)next
  d<-D[!is.na(D[[k]])&D[[k]]%in%c(0,j-1),];d$x<-as.integer(d[[k]]==j-1)
  for(i in 1:4){sub<-switch(i,d,d,d[d$case==0,],d[d$case==1,]);adj<-if(i==2)c('age10','female','case') else character();p0<-mean(sub$any[sub$x==0]);p1<-mean(sub$any[sub$x==1]);assoc[[length(assoc)+1]]<-cbind(factor=k,label=l,category=lv[j],reference=lv[1],model=c('Pooled crude','Pooled age/sex + clinic (conditional association)','Controls crude','Cases crude')[i],N_ref=sum(sub$x==0),N_category=sum(sub$x==1),prop_ref=p0,prop_category=p1,crude_difference=p1-p0,crude_ratio=p1/p0,F(sub,'any','x',adj))}
  for(i in seq_along(keys))dom[[length(dom)+1]]<-cbind(factor=k,label=l,category=lv[j],reference=lv[1],domain=labs[i],F(d,keys[i],'x',c('age10','female','case')))
  for(cutoff in c(2,4)){d$out<-as.integer(d$burden>=cutoff);s2[[length(s2)+1]]<-cbind(factor=l,category=lv[j],reference=lv[1],min_domains=cutoff,F(d,'out','x',c('age10','female','case')))}
 }
}
W(do.call(rbind,p2),'P2_T2_T3_factor_proportions');z<-do.call(rbind,assoc);z$BH_within_model<-ave(z$p,z$model,FUN=function(p)p.adjust(p,'BH'));W(z,'P2_T4_factor_models');z<-do.call(rbind,dom);z$BH_all_contrasts<-p.adjust(z$p,'BH');W(z,'P2_S_domain_exploratory');W(do.call(rbind,s2),'P2_S_burden_sensitivity')
# Compare numerically: key outputs use identical loop order. R optimiser/CI rounding may differ slightly.
checks<-list()
for(n in c('P1_T2_domain_summary','P1_T4_burden_counts','P1_S_severity','P1_T3_regression','P1_S_recorded_pairs','P1_T4_burden_models','P1_S_sensitivity','P2_T2_T3_factor_proportions','P2_T4_factor_models','P2_S_domain_exploratory','P2_S_burden_sensitivity')){
 a<-read.csv(file.path('tables',paste0(n,'.csv')));b<-read.csv(file.path('R_validation',paste0(n,'.csv')));stopifnot(nrow(a)==nrow(b));for(k in intersect(names(a),names(b))){if(is.numeric(a[[k]])&&is.numeric(b[[k]])){x<-a[[k]];y<-b[[k]];ok<-isTRUE(all.equal(x,y,tolerance=1e-4,check.attributes=FALSE));checks[[length(checks)+1]]<-data.frame(table=n,column=k,within_tolerance=ok)}}
};W(do.call(rbind,checks),'comparison_checks');capture.output(sessionInfo(),file='R_validation/R_session.txt');cat('R validation outputs written. Inspect comparison_checks.csv; discrepancies are not automatically suppressed.\n')
