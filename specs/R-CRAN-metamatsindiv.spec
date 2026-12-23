%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  metamatsindiv
%global packver   1.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          Mathematical Modeling of Metastases

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5
Requires:         R-core >= 3.5
BuildRequires:    R-CRAN-ggplot2 >= 3.5.0
BuildRequires:    R-CRAN-scales >= 1.1.0
BuildRequires:    R-CRAN-cli 
BuildRequires:    R-CRAN-glue 
BuildRequires:    R-grid 
BuildRequires:    R-CRAN-magrittr 
BuildRequires:    R-CRAN-Rcpp 
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-CRAN-rlist 
BuildRequires:    R-CRAN-tidyr 
BuildRequires:    R-CRAN-transport 
BuildRequires:    R-CRAN-dplyr 
BuildRequires:    R-CRAN-nloptr 
BuildRequires:    R-CRAN-purrr 
BuildRequires:    R-CRAN-tibble 
BuildRequires:    R-methods 
BuildRequires:    R-CRAN-RcppArmadillo 
BuildRequires:    R-CRAN-BH 
Requires:         R-CRAN-ggplot2 >= 3.5.0
Requires:         R-CRAN-scales >= 1.1.0
Requires:         R-CRAN-cli 
Requires:         R-CRAN-glue 
Requires:         R-grid 
Requires:         R-CRAN-magrittr 
Requires:         R-CRAN-Rcpp 
Requires:         R-CRAN-rlang 
Requires:         R-CRAN-rlist 
Requires:         R-CRAN-tidyr 
Requires:         R-CRAN-transport 
Requires:         R-CRAN-dplyr 
Requires:         R-CRAN-nloptr 
Requires:         R-CRAN-purrr 
Requires:         R-CRAN-tibble 
Requires:         R-methods 

%description
Builds and fits mechanistic models of the metastatic process, based on the
size-structured model of Iwata et al. (2000) <doi:10.1006/jtbi.2000.1075>.
A transport partial differential equation describes the size distribution
of the metastases. A model combines three components: the growth of the
primary tumor, the growth of the metastases, and the dissemination rate at
which new metastases are seeded. Predefined Gompertz, exponential and
logistic growth laws, with dormancy or resection of the primary tumor, can
be combined or replaced by user-defined functions. The package computes
the number and size distribution of the metastases over time, simulates
patients, and fits the parameters of a patient to the sizes of their
metastases.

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
