%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  ddml
%global packver   1.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          Double/Debiased Machine Learning

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.3
Requires:         R-core >= 4.3
BuildArch:        noarch
BuildRequires:    R-CRAN-xgboost >= 3.0.0
BuildRequires:    R-CRAN-generics 
BuildRequires:    R-CRAN-glmnet 
BuildRequires:    R-graphics 
BuildRequires:    R-CRAN-MASS 
BuildRequires:    R-CRAN-Matrix 
BuildRequires:    R-methods 
BuildRequires:    R-CRAN-nnls 
BuildRequires:    R-CRAN-pbapply 
BuildRequires:    R-CRAN-quadprog 
BuildRequires:    R-CRAN-ranger 
BuildRequires:    R-stats 
Requires:         R-CRAN-xgboost >= 3.0.0
Requires:         R-CRAN-generics 
Requires:         R-CRAN-glmnet 
Requires:         R-graphics 
Requires:         R-CRAN-MASS 
Requires:         R-CRAN-Matrix 
Requires:         R-methods 
Requires:         R-CRAN-nnls 
Requires:         R-CRAN-pbapply 
Requires:         R-CRAN-quadprog 
Requires:         R-CRAN-ranger 
Requires:         R-stats 

%description
Estimate common reduced form and structural parameters using
double/debiased machine learning (e.g., Chernozhukov et al. (2018)
<doi:10.1111/ectj.12097>, Ahrens et al. (2026)
<doi:10.1257/jel.20261758>). 'ddml' simplifies estimation based on
(short-)stacking as discussed in Ahrens et al. (2025)
<doi:10.1002/jae.3103>, which leverages multiple base learners to increase
robustness to the underlying data generating process.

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
