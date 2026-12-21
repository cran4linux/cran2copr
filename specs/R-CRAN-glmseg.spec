%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  glmseg
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Change-Point Detection in Regression Models via the Max-EM Algorithm

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1
Requires:         R-core >= 4.1
BuildArch:        noarch
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-glmnet 
BuildRequires:    R-graphics 
BuildRequires:    R-CRAN-gtools 
Requires:         R-stats 
Requires:         R-CRAN-glmnet 
Requires:         R-graphics 
Requires:         R-CRAN-gtools 

%description
Detection of an unknown number of change-points in regression models using
the max-EM algorithm, which combines a constrained hidden Markov model
with a Classification-EM step. Supports Gaussian (homoscedastic and
heteroscedastic), logistic, Poisson, and Weibull accelerated failure time
(survival) regression, with covariates, Fused-Lasso and Binary
Segmentation initializations, and model selection via BIC (with an
optional modified penalty to curb over-segmentation). The method is
described in Diabate, Nuel and Bouaziz (2025)
<doi:10.1016/j.csda.2025.108278>.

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
