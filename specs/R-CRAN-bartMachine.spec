%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  bartMachine
%global packver   1.4.4
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.4.4
Release:          1%{?dist}%{?buildtag}
Summary:          Bayesian Additive Regression Trees

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 2.14.0
Requires:         R-core >= 2.14.0
BuildArch:        noarch
BuildRequires:    R-CRAN-bartMachineJARs >= 1.2.2
BuildRequires:    R-CRAN-rJava 
BuildRequires:    R-CRAN-randomForest 
BuildRequires:    R-CRAN-missForest 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-ggplot2 
BuildRequires:    R-grid 
BuildRequires:    R-CRAN-checkmate 
BuildRequires:    R-CRAN-matrixStats 
BuildRequires:    R-grDevices 
Requires:         R-CRAN-bartMachineJARs >= 1.2.2
Requires:         R-CRAN-rJava 
Requires:         R-CRAN-randomForest 
Requires:         R-CRAN-missForest 
Requires:         R-stats 
Requires:         R-CRAN-ggplot2 
Requires:         R-grid 
Requires:         R-CRAN-checkmate 
Requires:         R-CRAN-matrixStats 
Requires:         R-grDevices 

%description
Fits Bayesian additive regression trees (BART), a Bayesian nonparametric
machine-learning method, for regression and classification. Provides
posterior inference, credible and prediction intervals, variable
selection, interaction analysis, partial-dependence plots,
cross-validation, and optional graphics processing unit (GPU) acceleration
through 'TornadoVM'.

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
