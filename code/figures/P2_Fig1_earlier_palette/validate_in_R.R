args <- commandArgs(trailingOnly=TRUE)
stopifnot(length(args)==1L)
D <- read.csv(args[1], check.names=FALSE)
p <- read.csv('R_validated_pooled_categories.csv', check.names=FALSE)
x <- read.csv('validated_pooled_contrasts.csv', check.names=FALSE)
stopifnot(nrow(D)==168, sum(D$case==0)==84, sum(D$case==1)==84, sum(D$any)==144,
          all(D$any==as.integer(rowSums(D[c('PA','EA','SA','PN','EN')])>0)),
          sum(is.na(D$household_size))==3, nrow(p)==32, nrow(x)==18, length(unique(x$factor))==14)
eq <- function(a,b) isTRUE(all.equal(as.numeric(a),as.numeric(b),tolerance=1e-9))
for(i in seq_len(nrow(p))) {
 r <- p[i,]; s <- D$any[which(D[[r$factor]]==r$category_code)]
 n <- length(s); k <- sum(s); v <- k/n; z <- qnorm(.975); den <- 1+z*z/n
 mid <- (v+z*z/(2*n))/den; h <- z*sqrt(v*(1-v)/n+z*z/(4*n*n))/den
 stopifnot(n==r$N,k==r$met,eq(c(v,max(0,mid-h),min(1,mid+h)),c(r$proportion,r$low95,r$high95)))
}
for(i in seq_len(nrow(x))) {
 r <- x[i,]; a <- p[p$factor==r$factor & p$category==r$reference,]; b <- p[p$factor==r$factor & p$category==r$comparison,]
 stopifnot(nrow(a)==1,nrow(b)==1,eq(c(a$met,a$N,b$met,b$N),c(r$ref_met,r$ref_N,r$comp_met,r$comp_N)),
 eq(100*c(a$proportion,a$low95,a$high95,b$proportion,b$low95,b$high95,b$proportion-a$proportion),c(r$ref_percent,r$ref_lower95,r$ref_upper95,r$comp_percent,r$comp_lower95,r$comp_upper95,r$difference_pp)))
}
cat('PASS: 168 records; 32 pooled category counts and Wilson intervals; 18 contrast endpoints and differences.\n')
