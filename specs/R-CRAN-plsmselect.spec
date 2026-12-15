%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  plsmselect
%global packver   0.2.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.0
Release:          1%{?dist}%{?buildtag}
Summary:          Linear and Smooth Predictor Modelling with Penalisation and Variable Selection

License:          GPL-2
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildArch:        noarch
BuildRequires:    R-CRAN-survival >= 2.43.3
BuildRequires:    R-CRAN-glmnet >= 2.0
BuildRequires:    R-CRAN-mgcv >= 1.8.26
BuildRequires:    R-CRAN-dplyr >= 0.7.8
Requires:         R-CRAN-survival >= 2.43.3
Requires:         R-CRAN-glmnet >= 2.0
Requires:         R-CRAN-mgcv >= 1.8.26
Requires:         R-CRAN-dplyr >= 0.7.8

%description
Fit a model with potentially many linear and smooth predictors.
Interaction effects can also be quantified. Variable selection is done
using penalisation. For l1-type penalties we use iterative steps
alternating between using linear predictors (lasso) and smooth predictors
(generalised additive model).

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
