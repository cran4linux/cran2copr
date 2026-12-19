%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  demography
%global packver   3.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          3.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          Forecasting Mortality, Fertility, Migration and Population Data

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.4
Requires:         R-core >= 3.4
BuildArch:        noarch
BuildRequires:    R-CRAN-forecast >= 9.1.0
BuildRequires:    R-CRAN-ftsa >= 6.4
BuildRequires:    R-CRAN-HMDHFDplus >= 2.0.8
BuildRequires:    R-CRAN-rainbow 
BuildRequires:    R-CRAN-cobs 
BuildRequires:    R-CRAN-mgcv 
BuildRequires:    R-CRAN-strucchange 
Requires:         R-CRAN-forecast >= 9.1.0
Requires:         R-CRAN-ftsa >= 6.4
Requires:         R-CRAN-HMDHFDplus >= 2.0.8
Requires:         R-CRAN-rainbow 
Requires:         R-CRAN-cobs 
Requires:         R-CRAN-mgcv 
Requires:         R-CRAN-strucchange 

%description
Functions for demographic analysis including lifetable calculations;
Lee-Carter modelling; functional data analysis of mortality rates,
fertility rates, net migration numbers; and stochastic population
forecasting.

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
