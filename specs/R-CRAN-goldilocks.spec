%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  goldilocks
%global packver   1.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Adaptive Trial Designs for Survival and Binary Endpoints

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildRequires:    R-CRAN-dplyr >= 1.0.0
BuildRequires:    R-CRAN-survival 
BuildRequires:    R-parallel 
BuildRequires:    R-CRAN-pbmcapply 
BuildRequires:    R-CRAN-PWEALL 
BuildRequires:    R-CRAN-Rcpp 
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-BH 
Requires:         R-CRAN-dplyr >= 1.0.0
Requires:         R-CRAN-survival 
Requires:         R-parallel 
Requires:         R-CRAN-pbmcapply 
Requires:         R-CRAN-PWEALL 
Requires:         R-CRAN-Rcpp 
Requires:         R-CRAN-rlang 
Requires:         R-stats 

%description
Implements Goldilocks adaptive trial designs for time-to-event and
fixed-time binary endpoints. Outcomes are generated with a piecewise
exponential model, with conjugate Gamma priors used for predictive
imputation. Final analyses may use log-rank, Cox, or restricted mean
survival time tests, a single-arm Kaplan-Meier Wald test, Bayesian
piecewise-exponential inference, frequentist risk differences, or Bayesian
beta-binomial inference. The method closely follows Broglio and colleagues
(2014) <doi:10.1080/10543406.2014.888569> and supports simulation of
design operating characteristics. Complete trial paths can be simulated
once and reused to calibrate stopping rules and final success thresholds
without repeating predictive imputation or model fitting. Prespecified
changes in endpoint timing use separate follow-up data cuts for success
and futility prediction, with reusable simulation paths for schedule
calibration.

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
