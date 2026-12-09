# Run from the extracted figure package folder.
m <- read.csv('R_validated_P1_T4_burden_models.csv', fileEncoding='UTF-8')
p <- read.csv('Python_reference_burden_models.csv', fileEncoding='UTF-8')
b <- read.csv('R_validated_P1_T4_burden_counts.csv')
d <- read.csv('figure_data.csv', fileEncoding='UTF-8')
stopifnot(identical(m$burden_category,p$burden_category),
          identical(d$burden_category[-1],m$burden_category),
          all(m$n==168),all(m$convergence==0),
          all(m$category_n==d$category_n[-1]))
for(k in c('OR','low95','high95','p')) {
  stopifnot(all(abs(m[[k]]-p[[k]]) <= 1e-6*abs(p[[k]])))
}
for(k in c('adjusted_OR','lower95','upper95','p')) {
  source <- c(adjusted_OR='OR',lower95='low95',upper95='high95',p='p')[[k]]
  stopifnot(isTRUE(all.equal(d[[k]][-1],m[[source]],tolerance=1e-12)))
}
ns <- sapply(list(0,1,2:3,4:5),function(x) sum(b$n[b$burden %in% x]))
stopifnot(all(ns==d$category_n),sum(ns)==168,all(tapply(b$n,b$case,sum)==84),
          d$adjusted_OR[1]==1,is.na(d$lower95[1]),is.na(d$upper95[1]),is.na(d$p[1]),
          all(d$lower95[-1]<d$adjusted_OR[-1]),all(d$upper95[-1]>d$adjusted_OR[-1]))
cat('PASS: model values, intervals, p-values, convergence, reference, category counts and clinic totals.\n')
