# Validate final profile contrasts in a separate local output directory.
args <- commandArgs(trailingOnly=TRUE)
stopifnot(length(args)==2, requireNamespace('logistf', quietly=TRUE))
D <- read.csv(file.path(args[1],'validation','analysis_input_reconstructed.csv'))
base <- args[2]; out <- file.path(base,'R_final_validation'); dir.create(out,recursive=TRUE,showWarnings=FALSE)
ref <- read.csv(file.path(base,'QC','P1_profile_reference.csv'),check.names=FALSE)
stopifnot(nrow(D)==168, sum(D$case)==84, sum(D$any)==144, all(D$burden==rowSums(D[c('PA','EA','SA','PN','EN')])), all(D$any==(D$burden>0)))
D$age10 <- (D$age-35)/10; D$score10 <- (D$total_score-25)/10
D$b1 <- as.integer(D$burden==1); D$b23 <- as.integer(D$burden %in% 2:3); D$b45 <- as.integer(D$burden %in% 4:5)
getfit <- function(d, rhs, term) {
  warns <- character()
  f <- withCallingHandlers(logistf::logistf(as.formula(paste('case ~',rhs)),data=d,pl=TRUE),warning=function(w){warns<<-c(warns,conditionMessage(w)); invokeRestart('muffleWarning')})
  j <- match(term,names(coef(f))); stopifnot(!is.na(j))
  data.frame(R_n=f$n, R_OR=exp(coef(f)[j]), R_low95=exp(f$ci.lower[j]), R_high95=exp(f$ci.upper[j]), R_p=f$prob[j], warnings=paste(warns,collapse=' | '),row.names=NULL)
}
a <- rbind(getfit(D,'any + age10 + female','any'),getfit(D,'b1+b23+b45+age10+female','b1'),getfit(D,'b1+b23+b45+age10+female','b23'),getfit(D,'b1+b23+b45+age10+female','b45'),getfit(subset(D,!(case==0 & prior==1)),'any + age10 + female','any'),getfit(D,'burden+age10+female','burden'),getfit(D,'score10+age10+female','score10'))
z <- cbind(ref,a); close <- function(x,y) is.finite(x)&is.finite(y)&abs(x-y)<=1e-6+1e-4*abs(y)
z$numeric_pass <- z$n==z$R_n & close(z$R_OR,z$profile_OR)&close(z$R_low95,z$profile_low95)&close(z$R_high95,z$profile_high95)&abs(z$R_p-z$profile_p)<=1e-12+1e-3*abs(z$profile_p)
z$all_pass <- z$numeric_pass & z$warnings==''
write.csv(z,file.path(out,'P1_final_profile_logistf.csv'),row.names=FALSE)
write.csv(data.frame(contrasts=nrow(z),numeric_pass=sum(z$numeric_pass),warnings=sum(z$warnings!=''),all_pass=all(z$all_pass)),file.path(out,'summary.csv'),row.names=FALSE)
writeLines(c(capture.output(sessionInfo()),paste('logistf',packageVersion('logistf'))),file.path(out,'R_session.txt'))
print(z[c('contrast','R_OR','R_low95','R_high95','R_p','all_pass')]); if(!all(z$all_pass)) stop('Final profile validation failed.')
