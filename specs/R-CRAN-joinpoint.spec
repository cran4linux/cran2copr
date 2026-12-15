%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  joinpoint
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Trend Analysis by Joinpoint Regression

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1
Requires:         R-core >= 4.1
BuildRequires:    R-CRAN-ggplot2 >= 4.0.0
BuildRequires:    R-CRAN-scales >= 1.3.0
BuildRequires:    R-grDevices 
BuildRequires:    R-CRAN-Rcpp 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-CRAN-ggplot2 >= 4.0.0
Requires:         R-CRAN-scales >= 1.3.0
Requires:         R-grDevices 
Requires:         R-CRAN-Rcpp 
Requires:         R-stats 
Requires:         R-utils 

%description
Fits joinpoint (segmented line) regression models for trend analysis of
rates, proportions, counts and other series (Kim et al. (2000)
<doi:10.1002/(SICI)1097-0258(20000215)19:3%%3C335::AID-SIM336%%3E3.0.CO;2-Z>).
Joinpoints are located by an exhaustive grid search (Lerman (1980)
<doi:10.2307/2346413>) and the number of joinpoints is selected by the
weighted Bayesian information criterion, BIC, BIC3, modified BIC, data
dependent selection, the sequential permutation test or a Monte Carlo
likelihood ratio test. Provides annual percent change (APC) and average
annual percent change (AAPC) estimates with parametric and empirical
quantile confidence intervals (Kim et al. (2017) <doi:10.1002/sim.7344>),
heteroscedastic and autocorrelated error options, Poisson and logistic
joinpoint models (Czajkowski et al. (2008) <doi:10.1002/sim.3017>),
covariate adjustment, continuous joinpoints (Hudson (1966)
<doi:10.1080/01621459.1966.10482198>), jump and comparability ratio
models, pairwise comparisons of trends (Kim et al. (2004)
<doi:10.1111/j.0006-341X.2004.00256.x>), clustering of contiguous age
groups, age adjustment, and 'ggplot2' graphics.

%prep
%setup -q -c -n %{packname}

# fix end of executable files
find -type f -executable -exec grep -Iq . {} \; -exec sed -i -e '$a\' {} \;
# prevent binary stripping
[ -d %{packname}/src ] && find %{packname}/src -type f -exec \
  sed -i 's@/usr/bin/strip@/usr/bin/true@g' {} \; || true
[ -d %{packname}/src ] && find %{packname}/src/Make* -type f -exec \
  sed -i 's@-g0@@g' {} \; || true
# don't allow local prefix in executable scripts
find -type f -executable -exec sed -Ei 's@#!( )*/usr/local/bin@#!/usr/bin@g' {} \;

%build

%install

mkdir -p %{buildroot}%{rlibdir}
%{_bindir}/R CMD INSTALL -l %{buildroot}%{rlibdir} %{packname}
test -d %{packname}/src && (cd %{packname}/src; rm -f *.o *.so)
rm -f %{buildroot}%{rlibdir}/R.css
# remove buildroot from installed files
find %{buildroot}%{rlibdir} -type f -exec sed -i "s@%{buildroot}@@g" {} \;

%files
%{rlibdir}/%{packname}
