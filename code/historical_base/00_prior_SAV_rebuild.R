# Run with Rscript rebuild_from_sav.R "/path/to/Trauma and mental ds Worksheet 7a.sav" tables
args <- commandArgs(trailingOnly=TRUE)
if (length(args) != 2L) stop("Supply a source SAV file and a directory for aggregate tables.")
out <- args[2]
dir.create(out, showWarnings=FALSE, recursive=TRUE)
write_table <- function(x, name) write.csv(x, file.path(out,name), row.names=FALSE, na="")
raw <- foreign::read.spss(args[1], to.data.frame=TRUE, use.value.labels=FALSE)
stopifnot(nrow(raw)==168L, ncol(raw)==211L, !anyDuplicated(raw$SerialNumber))
clinic <- as.integer(raw$CaseControlReversed)  # 1 = mental health clinic
stopifnot(all(clinic == 1L - raw$Case_Control_grps), all(table(clinic)==84L),
          all(table(raw$Matching_ID,clinic)==1L))

items <- raw[, match("Hunger",names(raw)):match("Family_support",names(raw))]
stopifnot(ncol(items)==28L)
rev_items <- c(2,5,7,13,19,26,28)
scored <- items+1
scored[,rev_items] <- 5-items[,rev_items]
domain_items <- list("Physical abuse"=c(9,11,12,15,17), "Emotional abuse"=c(3,8,14,18,25),
                     "Sexual abuse"=c(20,21,23,24,27), "Physical neglect"=c(1,2,4,6,26),
                     "Emotional neglect"=c(5,7,13,19,28))
cutoffs <- c(9,12,8,9,14)
scores <- sapply(domain_items, function(i) rowSums(scored[,i]))
flags <- sweep(scores,2,cutoffs,FUN=">=")
stored <- raw[,c("PhysicalAbus","EmotionAbus","SexAbuse","NeglectPhy","NeglectEmo")]
burden <- rowSums(flags)
any_trauma <- as.integer(burden > 0)
stopifnot(!anyNA(flags), all(flags==as.matrix(stored)), all(burden==raw$TotalAbuse),
          all(any_trauma==raw$ChildTruama))
ghq <- raw[,match("Concentrate",names(raw)):match("Feeling_happy",names(raw))]
stopifnot(all(rowSums(ghq[clinic==0,] >= 2) < 4))
clinic_names <- c("Screen-negative general outpatients","Psychiatric cases")

# Person-level percentages in each sampled clinic.
by_clinic <- function(mask, label) {
  do.call(rbind,lapply(0:1, function(g) {
    n <- sum(mask[clinic==g])
    N <- sum(clinic==g)
    data.frame(measure=label,clinic=clinic_names[g+1],n=n,N=N,percent=100*n/N)
  }))
}
paper1 <- by_clinic(any_trauma==1,"Any of five domains")
for (k in seq_along(domain_items)) {
  paper1 <- rbind(paper1,by_clinic(flags[,k],names(domain_items)[k]))
}
for (k in 0:5) paper1 <- rbind(paper1,by_clinic(burden==k,paste("Domain count",k)))
write_table(paper1,"paper1_clinic_counts.csv")

# 2 x 2 table OR with the usual large-sample log interval, reproducing dissertation Table 4.
cells <- table(clinic, any_trauma)
stopifnot(all(cells==matrix(c(22,2,62,82),2,2)))
crude_or <- (cells[2,2]*cells[1,1])/(cells[2,1]*cells[1,2])
log_margin <- qnorm(.975)*sqrt(sum(1/cells))
sex <- as.integer(trimws(as.character(raw$Gender)))
age10 <- (raw$Age - 35)/10
stopifnot(!anyNA(sex), identical(sort(unique(sex)),0:1),!anyNA(age10))
fit <- glm(clinic ~ any_trauma+age10+sex, family=binomial(),
           control=glm.control(epsilon=1e-12))
stopifnot(fit$converged)
b <- unname(coef(fit)["any_trauma"])
# Profile-likelihood CI for the coefficient of interest. At a fixed coefficient
# the offset profiles out the intercept, age and sex; the cutoff has one df.
profile_target <- function(beta) {
  restricted <- glm(clinic ~ age10+sex+offset(beta*any_trauma),family=binomial(),
                    control=glm.control(epsilon=1e-12))
  restricted$deviance - fit$deviance - qchisq(.95,df=1)
}
lower_beta <- uniroot(profile_target, c(b-5,b), tol=1e-9)$root
upper_beta <- uniroot(profile_target, c(b,b+5), tol=1e-9)$root

pair_data <- data.frame(id=raw$Matching_ID,case=clinic,trauma=any_trauma)
wide <- merge(subset(pair_data,case==1,select=c(id,trauma)),
              subset(pair_data,case==0,select=c(id,trauma)),by="id",suffixes=c("_case","_control"))
pairtab <- table(wide$trauma_case,wide$trauma_control)
stopifnot(all(pairtab==matrix(c(2,20,0,62),2,2)))
write_table(as.data.frame(pairtab,responseName="pairs"),"paper1_pair_table.csv")
discordant_case <- pairtab[2,1]
discordant_control <- pairtab[1,2]
exact <- binom.test(discordant_case,discordant_case+discordant_control)
odds <- function(p) p/(1-p)
models <- data.frame(
  analysis=c("Crude 2 by 2 table","Age- and sex-adjusted unconditional logistic regression",
             "Conditioning on recorded pairs, without age adjustment"),
  interval=c("Wald on log odds ratio","Profile likelihood","Exact binomial on discordant pairs"),
  odds_ratio=c(crude_or,exp(b),discordant_case/discordant_control),
  low95=c(crude_or*exp(-log_margin),exp(lower_beta),odds(exact$conf.int[1])),
  high95=c(crude_or*exp(log_margin),exp(upper_beta),odds(exact$conf.int[2])))
write_table(models,"paper1_design_estimates.csv")

# Reproduce category groupings from the original responses. The SAV PovertyCat
# value labels run in the opposite direction to the raw financial responses.
stopifnot(all(raw$FamilyTypeCat==as.integer(raw$Family_Type>0)),
          all(raw$HouseholdCat==as.integer(cut(raw$HouseholdNos,c(-Inf,5,10,Inf)))-1),
          all(raw$ReligiousFamilyCat==as.integer(raw$Religious_family>=2)),
          all(raw$PovertyCat==as.integer(raw$Poverty>=2)),
          all(raw$CommunitysupCat==as.integer(cut(raw$Community_support,c(-Inf,1,2,Inf)))-1),
          all(raw$AbusedParentsCat==as.integer(raw$Abused_parents==1)))
yes_no <- c("No","Yes")
spec <- function(name, variable, value, labels) {
  stopifnot(!anyNA(value), all(value %in% (seq_along(labels)-1L)))
  list(name=name, variable=variable, value=factor(value,levels=seq_along(labels)-1L,labels=labels))
}
fields <- list(
  spec("Childhood family structure","Family_Type",as.integer(raw$Family_Type>0),
       c("Monogamous","Polygamous, single-parent, foster or extended")),
  spec("People in the childhood household","HouseholdNos",raw$HouseholdCat,
       c("5 or fewer, as recorded","6 to 10","More than 10")),
  spec("Live-in domestic work in childhood","House_help",raw$House_help,yes_no),
  spec("Child in the family with special needs","Special_needs_child",raw$Special_needs_child,yes_no),
  spec("Parental excessive alcohol or drug use","Parents_subst_abuse",raw$Parents_subst_abuse,yes_no),
  spec("Family religiosity","Religious_family",as.integer(raw$Religious_family>=2),
       c("None or occasionally","Often or always")),
  spec("Parent believed participant or sibling was possessed","Evil_spirit_children",raw$Evil_spirit_children,yes_no),
  spec("Inconsistent parental discipline","Unfair_discipline",raw$Unfair_discipline,yes_no),
  spec("Parental monitoring","Parental_monitoring",raw$Parental_monitoring,c("Low","Moderate","High")),
  spec("Childhood household finances","Poverty",as.integer(raw$Poverty>=2),
       c("Very poor or poor","Comfortable or rich")),
  spec("Support from community, church or NGO","Community_support",raw$CommunitysupCat,
       c("None or very little","Some","Much or very plentiful")),
  spec("Grew up in a community with high crime","Crime_community",raw$Crime_community,yes_no),
  spec("Grew up in a poor community","Poor_community",raw$Poor_community,yes_no)
)
wilson_ci <- function(x,n) {
  z <- qnorm(.975)
  p <- x/n
  mid <- (p+z^2/(2*n))/(1+z^2/n)
  radius <- z*sqrt(p*(1-p)/n+z^2/(4*n^2))/(1+z^2/n)
  100*c(max(0,mid-radius),min(1,mid+radius))
}
summarise_field <- function(field,eligible=rep(TRUE,length(clinic))) {
  do.call(rbind,lapply(levels(field$value),function(label) {
    select <- eligible & field$value==label
    ng <- sum(select & clinic==0)
    nc <- sum(select & clinic==1)
    g <- sum(any_trauma[select & clinic==0])
    cased <- sum(any_trauma[select & clinic==1])
    N <- sum(select)
    met <- g+cased
    ci_g <- wilson_ci(g,ng)
    ci_c <- wilson_ci(cased,nc)
    data.frame(characteristic=field$name,source_variable=field$variable,response=label,
               below=N-met,met=met,total=N,pooled_pct=100*met/N,
               general_met=g,general_total=ng,general_pct=100*g/ng,general_low95=ci_g[1],general_high95=ci_g[2],
               psychiatric_met=cased,psychiatric_total=nc,psychiatric_pct=100*cased/nc,
               psychiatric_low95=ci_c[1],psychiatric_high95=ci_c[2])
  }))
}
counts <- do.call(rbind,lapply(fields,summarise_field))
stopifnot(length(fields)==13L, nrow(counts)==29L,
          all(tapply(counts$total,counts$characteristic,sum)==168L),
          all(tapply(counts$below,counts$characteristic,sum)==24L),
          all(tapply(counts$general_total,counts$characteristic,sum)==84L),
          all(tapply(counts$psychiatric_total,counts$characteristic,sum)==84L))
write_table(counts,"paper2_rebuilt_table.csv")

# The tests reproduce common pooled summaries, treating persons as independent.
# They do not account for recruitment design. Keep them exploratory.
tests <- do.call(rbind,lapply(fields,function(field) {
  ct <- table(field$value,any_trauma)
  asy <- suppressWarnings(chisq.test(ct,correct=FALSE))
  data.frame(characteristic=field$name,pearson_x2=as.numeric(asy$statistic),df=as.numeric(asy$parameter),
             pearson_p=asy$p.value,fisher_two_sided_p=fisher.test(ct)$p.value)
}))
write_table(tests,"paper2_pooled_test_checks.csv")

# The questionnaire says household members included the respondent. Show what
# changes in that factor alone when the three zero entries are set aside.
stopifnot(sum(raw$HouseholdNos==0L)==3L)
household <- summarise_field(fields[[2]],raw$HouseholdNos>0)
write_table(household,"paper2_household_size_sensitivity.csv")

# Additional Section C item whose row is not visible in the supplied photograph.
additional <- spec("Parent or caregiver experienced maltreatment in childhood",
                   "Abused_parents",raw$Abused_parents,c("No","Yes","Does not know"))
write_table(summarise_field(additional),"paper2_additional_section_c_item.csv")

# Illustration of clinic composition. The standardisation uses equal clinic
# weights on purpose and describes this sample, not the Uyo population.
work <- counts[counts$source_variable=="House_help",]
work$equal_clinic_pct <- (work$general_pct+work$psychiatric_pct)/2
selected <- c("pooled_pct","general_pct","psychiatric_pct","equal_clinic_pct")
contrast <- data.frame(summary=selected,domestic_work_no=as.numeric(work[1,selected]),
                       domestic_work_yes=as.numeric(work[2,selected]))
contrast$difference_pp <- contrast$domestic_work_yes-contrast$domestic_work_no
write_table(contrast,"paper2_domestic_work_contrast.csv")

capture.output(sessionInfo(),file=file.path(out,"R_session.txt"))
cat("Rebuilt both endpoints and the 13 photographed factors from 168 source records.\n")
