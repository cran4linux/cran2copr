%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  tsengine
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Transfer Function and Box-Jenkins Time Series Modeling

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5
Requires:         R-core >= 3.5
BuildRequires:    R-CRAN-Rcpp 
BuildRequires:    R-graphics 
BuildRequires:    R-grDevices 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-RcppArmadillo 
Requires:         R-CRAN-Rcpp 
Requires:         R-graphics 
Requires:         R-grDevices 
Requires:         R-stats 

%description
Fits Box-Jenkins ARIMA and multi-input transfer-function models by
conditional or exact maximum likelihood, with automatic detection of
additive, innovative, level-shift and transitory-change outliers (Chen and
Liu (1993) <doi:10.1080/01621459.1993.10594321>), automatic ARIMA
identification with any number of seasonal periods (Hyndman and Khandakar
(2008) <doi:10.18637/jss.v027.i03>), optionally robust to outliers (Gómez
and Maravall (2001) <doi:10.1002/9781118032978.ch7>), and Exponential
Smoothing fitted through its ARIMA reduced form. The estimation engine is
written in C++ on top of 'Armadillo', with a bundled
quasi-Newton/trust-region optimizer.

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
