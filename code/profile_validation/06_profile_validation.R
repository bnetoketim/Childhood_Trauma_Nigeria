# Stage 6 independent validation with established logistf package.
# Rscript 06_profile_validation.R ORIGINAL_ANALYSIS_ROOT STAGE6_ROOT
# No pair-based models; reads the previously raw-SAV-validated derived dataset.
args <- commandArgs(trailingOnly=TRUE)
stopifnot(length(args)==2, requireNamespace('logistf',quietly=TRUE))
source_root <- normalizePath(args[1],mustWork=TRUE)
root <- normalizePath(args[2],mustWork=TRUE)
out <- file.path(root,'R_profile_validation'); dir.create(out,showWarnings=FALSE)
D <- read.csv(file.path(source_root,'validation','analysis_input_reconstructed.csv'),check.names=FALSE)
stopifnot(nrow(D)==168, all(table(D$case)==84),sum(D$any)==144,
          all(D$burden==rowSums(D[c('PA','EA','SA','PN','EN')])))
D$age10 <- (D$age-35)/10
keys <- setNames(c('PA','EA','SA','PN','EN'),c('Physical abuse','Emotional abuse','Sexual abuse','Physical neglect','Emotional neglect'))
ref <- read.csv(file.path(root,'Paper2','tables','P2_T2_T3_factor_proportions.csv'))
ref <- ref[ref$clinic=='Pooled',]
readq <- function(n) read.csv(file.path(root,'QC',paste0(n,'.csv')),check.names=FALSE)
fit_one <- function(d,y,x,adj) {
  f <- reformulate(c(x,adj), response=y)
  warnings <- character()
  fit <- withCallingHandlers(logistf::logistf(f,data=d,pl=TRUE,plconf=2),warning=function(w) { warnings <<- c(warnings,conditionMessage(w)); invokeRestart('muffleWarning') })
  i <- match(x,names(fit$coefficients)); stopifnot(!is.na(i))
  data.frame(R_n=fit$n,R_OR=exp(fit$coefficients[i]),R_low95=exp(fit$ci.lower[i]),R_high95=exp(fit$ci.upper[i]),R_p=fit$prob[i],warnings=paste(warnings,collapse=' | '),row.names=NULL)
}
validate <- function(n,mode) {
  a <- readq(n)
  results <- lapply(seq_len(nrow(a)),function(i) {
    r <- a[i,]
    if(mode=='P1') return(fit_one(D,'case',unname(keys[r$domain]),c('age10','female')))
    f <- ref[ref$factor==r$factor,]
    k0 <- f$category_code[f$category==r$reference]; k1 <- f$category_code[f$category==r$category]
    stopifnot(length(k0)==1,length(k1)==1)
    d <- D[D[[r$factor]] %in% c(k0,k1),]; d$x <- as.integer(d[[r$factor]]==k1)
    fit_one(d,if(mode=='any') 'any' else unname(keys[r$domain]),'x',c('age10','female','case'))
  })
  z <- cbind(a,do.call(rbind,results)); z$R_q <- p.adjust(z$R_p,method='BH')
  # Point estimate and interval comparisons on log scale; p/q comparison combines absolute and relative tolerance.
  near <- function(a,b) is.finite(a)&is.finite(b)&abs(a-b)<=1e-6+1e-3*abs(b)
  lognear <- function(a,b) is.finite(a)&is.finite(b)&a>0&b>0&abs(log(a)-log(b))<1e-3
  z$pass <- with(z,R_n==n & lognear(R_OR,profile_OR) & lognear(R_low95,profile_low95) & lognear(R_high95,profile_high95) & near(R_p,profile_p) & near(R_q,profile_q) & ((R_q<.05)==(profile_q<.05)))
  z$review_warning <- nzchar(z$warnings)
  write.csv(z,file.path(out,paste0(n,'_logistf.csv')),row.names=FALSE)
  data.frame(family=n,models=nrow(z),numeric_pass=sum(z$pass,na.rm=TRUE),warnings=sum(z$review_warning),BH_q_below_0.05=sum(z$R_q<.05,na.rm=TRUE),all_pass=all(z$pass) && !any(z$review_warning))
}
summary <- rbind(validate('P1_domain_profile_robustness','P1'),validate('P2_any_profile_robustness','any'),validate('P2_domains_profile_robustness','domains'))
write.csv(summary,file.path(out,'profile_validation_summary.csv'),row.names=FALSE)
capture.output(sessionInfo(),file=file.path(out,'R_session.txt'))
print(summary,row.names=FALSE)
if(!isTRUE(all(summary$all_pass))) { cat('Review numerical differences or warnings before analysis freeze.\n'); quit(status=1) }
cat('All 113 profile checks agree without recorded warnings. Review before freeze.\n')
