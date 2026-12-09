# Independent verification of the additional exploratory and sensitivity analyses.
args <- commandArgs(trailingOnly=TRUE)
stopifnot(length(args)==3, requireNamespace('logistf', quietly=TRUE))
source_root <- normalizePath(args[1],mustWork=TRUE)
stage <- normalizePath(args[2],mustWork=TRUE)
root <- normalizePath(args[3],mustWork=TRUE)
out <- file.path(root,'R_additional_validation'); dir.create(out,showWarnings=FALSE)
D <- read.csv(file.path(source_root,'validation','analysis_input_reconstructed.csv'),check.names=FALSE)
keys <- c('PA','EA','SA','PN','EN')
stopifnot(nrow(D)==168, all(table(D$case)==84), all(complete.cases(D[c(keys,'age','female','case')])), all(D$burden==rowSums(D[keys])), sum(D$any)==144)
D$age10 <- (D$age-35)/10
D$burden4 <- rowSums(D[c('PA','EA','SA','EN')]); D$any4 <- as.integer(D$burden4>0)
run_fit <- function(d,y,terms,targets) {
  f <- reformulate(terms,response=y); warn <- character()
  ix <- match(targets,colnames(model.matrix(f,d))); stopifnot(!anyNA(ix))
  fit <- withCallingHandlers(logistf::logistf(f,data=d,pl=TRUE,plconf=ix), warning=function(w) {warn <<- c(warn,conditionMessage(w)); invokeRestart('muffleWarning')})
  i <- match(targets,names(fit$coefficients)); stopifnot(!anyNA(i))
  data.frame(R_n=fit$n,R_OR=exp(fit$coefficients[i]),R_low95=exp(fit$ci.lower[i]),R_high95=exp(fit$ci.upper[i]),R_p=fit$prob[i],warnings=paste(warn,collapse=' | '),row.names=NULL)
}
compare <- function(filename, results, adjust=FALSE) {
  a <- read.csv(file.path(root,paste0(filename,'.csv')),check.names=FALSE)
  stopifnot(nrow(a)==nrow(results))
  z <- cbind(a,results)
  near <- function(a,b) is.finite(a)&is.finite(b)&abs(a-b)<=1e-6+1e-3*abs(b)
  lognear <- function(a,b) is.finite(a)&is.finite(b)&a>0&b>0&abs(log(a)-log(b))<1e-3
  z$pass <- with(z,R_n==n & lognear(R_OR,profile_OR) & lognear(R_low95,profile_low95) & lognear(R_high95,profile_high95) & near(R_p,profile_p))
  if(adjust) {z$R_q <- p.adjust(z$R_p,'BH'); z$pass <- z$pass & near(z$R_q,z$profile_q) & ((z$R_q<.05)==(z$profile_q<.05))}
  z$review_warning <- nzchar(z$warnings)
  write.csv(z,file.path(out,paste0(filename,'_logistf.csv')),row.names=FALSE)
  data.frame(family=filename,contrasts=nrow(z),numeric_pass=sum(z$pass,na.rm=TRUE),warnings=sum(z$review_warning),all_pass=isTRUE(all(z$pass))&&!any(z$review_warning))
}
a <- read.csv(file.path(root,'P1_mutually_adjusted.csv'))
stopifnot(identical(as.character(a$variable),keys))
s1 <- compare('P1_mutually_adjusted',run_fit(D,'case',c(keys,'age10','female'),keys),TRUE)
a <- read.csv(file.path(root,'P1_no_physical_neglect.csv'))
s2 <- compare('P1_no_physical_neglect',do.call(rbind,lapply(a$variable,function(k)run_fit(D,'case',c(k,'age10','female'),k))))
a <- read.csv(file.path(root,'P2_no_physical_neglect.csv'))
ref <- read.csv(file.path(stage,'Paper2','tables','P2_T2_T3_factor_proportions.csv')); ref <- ref[ref$clinic=='Pooled',]
s3 <- compare('P2_no_physical_neglect',do.call(rbind,lapply(seq_len(nrow(a)),function(i){r<-a[i,]; f<-ref[ref$factor==r$factor,]; k0<-f$category_code[f$category==r$reference]; k1<-f$category_code[f$category==r$category]; stopifnot(length(k0)==1,length(k1)==1); d<-D[D[[r$factor]] %in% c(k0,k1),]; d$x<-as.integer(d[[r$factor]]==k1); run_fit(d,'any4',c('x','age10','female','case'),'x')})),TRUE)
summary <- rbind(s1,s2,s3)
write.csv(summary,file.path(out,'additional_validation_summary.csv'),row.names=FALSE)
capture.output(sessionInfo(),file=file.path(out,'R_session.txt'))
print(summary,row.names=FALSE)
if(!isTRUE(all(summary$all_pass))) quit(status=1)
