%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  TVSurvBART
%global packver   0.0.4
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.0.4
Release:          1%{?dist}%{?buildtag}
Summary:          Survival BART with Time-Varying Covariates and Random Effects

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildRequires:    R-CRAN-Rcpp >= 1.1.0
BuildRequires:    R-CRAN-dplyr 
BuildRequires:    R-CRAN-mvtnorm 
BuildRequires:    R-CRAN-nnet 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-RcppEigen 
BuildRequires:    R-CRAN-BH 
Requires:         R-CRAN-Rcpp >= 1.1.0
Requires:         R-CRAN-dplyr 
Requires:         R-CRAN-mvtnorm 
Requires:         R-CRAN-nnet 
Requires:         R-stats 
Requires:         R-utils 

%description
Fits a continuous-time Bayesian survival model for longitudinal data
recorded in counting-process (start-stop) form. The hazard combines a
baseline hazard (natural cubic spline or piecewise constant), a Bayesian
additive regression trees (BART) ensemble of the time-varying covariates
(Chipman, George and McCulloch (2010) <doi:10.1214/09-AOAS285>), and
subject-level random effects (a random intercept, optionally with a random
slope in time) with the covariance prior of Huang and Wand (2013)
<doi:10.1214/13-BA815>; the random effects can also be left out. Posterior
inference is by Markov chain Monte Carlo, with tree code adapted from the
'BART' package (Sparapani, Spanbauer and McCulloch (2021)
<doi:10.18637/jss.v097.i01>); the prediction functions return posterior
draws of the cumulative hazard for training and new subjects.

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
