%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  ImputeRobust
%global packver   1.3-1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.3.1
Release:          1%{?dist}%{?buildtag}
Summary:          Robust Multiple Imputation with Generalized Additive Models for Location Scale and Shape

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.2.0
Requires:         R-core >= 3.2.0
BuildArch:        noarch
BuildRequires:    R-CRAN-gamlss 
BuildRequires:    R-CRAN-mice 
BuildRequires:    R-CRAN-purrr 
BuildRequires:    R-CRAN-extremevalues 
BuildRequires:    R-CRAN-gamlss.dist 
BuildRequires:    R-CRAN-lattice 
Requires:         R-CRAN-gamlss 
Requires:         R-CRAN-mice 
Requires:         R-CRAN-purrr 
Requires:         R-CRAN-extremevalues 
Requires:         R-CRAN-gamlss.dist 
Requires:         R-CRAN-lattice 

%description
Provides new imputation methods for the 'mice' package based on
generalized additive models for location, scale, and shape (GAMLSS) as
described in de Jong, van Buuren and Spiess
<doi:10.1080/03610918.2014.911894>.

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
