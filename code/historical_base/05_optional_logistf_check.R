# Optional independent package validation, after installing logistf and survival.
# install.packages('logistf')
D<-read.csv('validation/analysis_input_reconstructed.csv');D$age10<-(D$age-35)/10
if(!requireNamespace('logistf',quietly=TRUE))stop('Install logistf first')
f<-logistf::logistf(case~any+age10+female,data=D,pl=TRUE)
print(summary(f));print(cbind(OR=exp(coef(f)),low=exp(f$ci.lower),high=exp(f$ci.upper)))
# Compare conditional-likelihood formulation for non-separated domains; any-trauma is separated.
if(requireNamespace('survival',quietly=TRUE))print(summary(survival::clogit(case~PA+age10+strata(pair),data=D)))
