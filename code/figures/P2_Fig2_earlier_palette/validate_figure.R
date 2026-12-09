# Run from this extracted package directory:
# Rscript validate_figure.R '/path/to/Trauma and mental ds Worksheet 7a.sav'
# Or pass the reconstructed original-variable CSV (source.csv).
args <- commandArgs(trailingOnly=TRUE)
if(length(args)!=1L) stop('Supply the original SAV or original-variable CSV path.')
D <- if(grepl('\\.sav$',args[1],ignore.case=TRUE)) {
  if(!requireNamespace('foreign',quietly=TRUE)) stop('Install foreign first.')
  foreign::read.spss(args[1],to.data.frame=TRUE,use.value.labels=FALSE)
} else read.csv(args[1],check.names=FALSE)
T <- read.csv('validated_clinic_proportions.csv',stringsAsFactors=FALSE)
stopifnot(nrow(D)==168, all(D$ChildTruama %in% 0:1), all(D$Case_Control_grps %in% 0:1),sum(D$ChildTruama)==144)
stopifnot(sum(D$ChildTruama[D$Case_Control_grps==0])==82,sum(D$ChildTruama[D$Case_Control_grps==1])==62)
stopifnot(all((rowSums(D[,c('PhysicalAbus','EmotionAbus','SexAbuse','NeglectPhy','NeglectEmo')])>0) == as.logical(D$ChildTruama)))
F <- list(family_structure=ifelse(D$Family_Type==0,0,1),household_size=ifelse(D$HouseholdNos==0,NA,ifelse(D$HouseholdNos<=5,0,ifelse(D$HouseholdNos<=10,1,2))),domestic_work=D$House_help,special_needs=D$Special_needs_child,caregiver_trauma=D$Abused_parents,parent_substance=D$Parents_subst_abuse,religiosity=ifelse(D$Religious_family<=1,0,1),possession_belief=D$Evil_spirit_children,discipline=D$Unfair_discipline,monitoring=D$Parental_monitoring,household_poverty=ifelse(D$Poverty %in% c(2,3),0,1),community_support=ifelse(D$Community_support<=1,0,ifelse(D$Community_support==2,1,2)),community_crime=D$Crime_community,community_poverty=D$Poor_community)
stopifnot(length(F)==14,nrow(T)==96)
for(i in seq_len(nrow(T))) {
  a <- T[i,]; v <- F[[a$factor]]; stopifnot(!is.null(v)); keep <- !is.na(v)&v==a$category_code
  if(a$clinic=='Psychiatric cases') keep <- keep & D$Case_Control_grps==0
  if(a$clinic=='General outpatients') keep <- keep & D$Case_Control_grps==1
  n <- sum(keep); k <- sum(D$ChildTruama[keep]); stopifnot(n==a$N,k==a$met,abs(100*k/n-a$percent)<1e-9)
}
cat('PASS: 96/96 numerators, denominators and percentages reproduced.\n')
