# Export only the coded columns needed for reconstruction, into private storage.
args <- commandArgs(trailingOnly=TRUE)
stopifnot(length(args)==2L, requireNamespace('foreign',quietly=TRUE), !file.exists(args[2]))
r <- foreign::read.spss(args[1],to.data.frame=TRUE,use.value.labels=FALSE)
stopifnot(nrow(r)==168L,ncol(r)==211L,!anyDuplicated(names(r)),!anyNA(r$SerialNumber),!anyDuplicated(r$SerialNumber))
ctq <- c('Hunger','Care_and_protect','Called_names','Drunk_high_parents','Helped_me_feel_important','Dirty_clothes','Felt_loved','Never_been_born','Hospital_bcos_of_beating','Nothing_I_want_to_change','Wounds_from_beating','Beaten_with_objects','Family_looked_out_for_us','Verbal_abuse_by_family','Physically_abused','Perfect_childhood','Others_noticed_beating_wounds','Family_member_hated_me','Family_close_to_each_other','Tried_to_sexually_touch_me','Threatened_me_to_do_sexual_things','Best_family_in_the_world','Made_me_do_sexual_things_watch_sexual_things','Molested_me','Emotionally_abused','Took_me_to_hospital_when_sick','Sexually_abused','Family_support')
ghq <- c('Concentrate','Lost_sleep_over_worry','Playing_a_useful_part','Making_decisions','Constant_Strain','Overcome_difficulties','Enjoy_day_to_day_activities','Face_problems','Unhappy_depressed','Losing_confidence','Worthless_person','Feeling_happy')
stopifnot(identical(names(r)[match(ctq[1],names(r)):match(tail(ctq,1),names(r))],ctq),identical(names(r)[match(ghq[1],names(r)):match(tail(ghq,1),names(r))],ghq))
fields <- c('SerialNumber','Matching_ID','CaseControlReversed','Case_Control_grps','Age','Gender',ghq,ctq,'PhysicalAbTotal','EmotionAbTotal','SexualAbTotal','NeglectPhyT','NeglectEmoT','PhysicalAbus','EmotionAbus','SexAbuse','NeglectPhy','NeglectEmo','GradPhyAbuse','GradEmotion','GradSexual','GradNeglectPhy','GradNeglectEmo','TotalAbuse','ChildTruama','Past_Hx_of_mental_ds','Family_Hx_of_mental_ds','MaritalStatusCat','Education','Income','Ethnicity','Emotional_stress','AlcoholUseCat','Hard_DrugCat','Family_Type','HouseholdNos','House_help','Special_needs_child','Abused_parents','Parents_subst_abuse','Religious_family','Evil_spirit_children','Unfair_discipline','Parental_monitoring','Poverty','Community_support','Crime_community','Poor_community')
stopifnot(all(fields %in% names(r)))
x <- r[,fields,drop=FALSE]
# Some SPSS numeric codes are stored as strings. Reject non-numeric nonmissing values.
for(k in names(x)) {
 v <- x[[k]]
 if(!is.numeric(v)) {
  t <- trimws(as.character(v)); z <- suppressWarnings(as.numeric(t)); stopifnot(!any(is.na(z)&!is.na(t)&nzchar(t))); x[[k]] <- z
 }
}
stopifnot(!anyNA(x$SerialNumber),!anyDuplicated(x$SerialNumber),all(x$CaseControlReversed==1-x$Case_Control_grps),all(table(x$CaseControlReversed)==84L))
write.csv(x,args[2],row.names=FALSE,na='')
cat('SAV coded-column export passed: 168 records; 84 per clinical group; no free-text fields exported.\n')
