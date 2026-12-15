%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  hyperutils
%global packver   0.2.8
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.8
Release:          1%{?dist}%{?buildtag}
Summary:          Fast Exploratory Analysis, Non-Compartmental Analysis and Custom Outputs for Clinical Pharmacology

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel > 3.6
Requires:         R-core > 3.6
BuildRequires:    R-CRAN-ggplot2 >= 3.4.0
BuildRequires:    R-CRAN-Rcpp >= 1.0.0
BuildRequires:    R-grDevices 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-CRAN-ggplot2 >= 3.4.0
Requires:         R-CRAN-Rcpp >= 1.0.0
Requires:         R-grDevices 
Requires:         R-stats 
Requires:         R-utils 

%description
Tools for the data work of clinical pharmacology. Reads 'NONMEM' style
datasets, runs data steps written in R syntax, draws exploratory plots and
builds descriptive tables of concentration-time data and covariates,
performs non-compartmental analysis of every dosing interval with
trapezoidal areas, rules for data below the limit of quantification,
best-fit selection of the terminal slope, steady-state measures and
partial areas, and builds custom 'ggplot2' figures and summary tables
(demographics, frequency, pivot and correlation tables) from plain lists
of settings. The numerical core is written in C++ with 'Rcpp', so large
studies are analysed in seconds.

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
