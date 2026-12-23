%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  bootlace
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Bootstrap Inference and Plots for Logistic, Emax and Cox Models

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-ggplot2 >= 4.0.0
BuildRequires:    R-CRAN-survival >= 3.4.1
BuildRequires:    R-CRAN-scales >= 1.2.0
BuildRequires:    R-CRAN-forestploter 
BuildRequires:    R-grid 
BuildRequires:    R-CRAN-plotROC 
Requires:         R-CRAN-ggplot2 >= 4.0.0
Requires:         R-CRAN-survival >= 3.4.1
Requires:         R-CRAN-scales >= 1.2.0
Requires:         R-CRAN-forestploter 
Requires:         R-grid 
Requires:         R-CRAN-plotROC 

%description
Case-resampling bootstrap inference for fitted binomial generalized linear
models (GLMs), logistic maximum-effect (Emax) exposure-response models and
Cox proportional hazards models. Returns percentile confidence intervals,
plus bias-corrected and accelerated (BCa) and profile-likelihood intervals
for Emax models (Efron and Tibshirani (1993, ISBN:978-0412042317)), and
warns when the number of events per variable is too low for the model
(Peduzzi et al. (1996) <doi:10.1016/S0895-4356(96)00236-3>). Companion
functions plot response curves with bootstrap confidence ribbons and
observed outcomes, forest plots of model effects, adjusted survival
curves, receiver operating characteristic (ROC) curves for one or more
models, and visual predictive checks of Cox models against observed
Kaplan-Meier curves. Also provides backwards stepwise model reduction by
likelihood ratio test.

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
