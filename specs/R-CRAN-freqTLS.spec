%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  freqTLS
%global packver   1.4.0.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.4.0.1
Release:          1%{?dist}%{?buildtag}
Summary:          Frequentist Inference for Thermal Load Sensitivity Models

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.2
Requires:         R-core >= 4.2
BuildRequires:    R-CRAN-ggplot2 >= 3.4.0
BuildRequires:    R-CRAN-cli >= 3.0.0
BuildRequires:    R-CRAN-MASS 
BuildRequires:    R-CRAN-nlme 
BuildRequires:    R-CRAN-nloptr 
BuildRequires:    R-parallel 
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-tibble 
BuildRequires:    R-CRAN-TMB 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-RcppEigen 
Requires:         R-CRAN-ggplot2 >= 3.4.0
Requires:         R-CRAN-cli >= 3.0.0
Requires:         R-CRAN-MASS 
Requires:         R-CRAN-nlme 
Requires:         R-CRAN-nloptr 
Requires:         R-parallel 
Requires:         R-CRAN-rlang 
Requires:         R-stats 
Requires:         R-CRAN-tibble 
Requires:         R-CRAN-TMB 
Requires:         R-utils 

%description
Fits frequentist thermal-load-sensitivity models using the framework
introduced by Noble, Arnold, Nakagawa, and Pottier (2026)
<doi:10.64898/2026.07.16.738378>. The default four-parameter log-logistic
(4PL) model uses a 'Template Model Builder' ('TMB') likelihood with the
midpoint parameterized directly by critical thermal maximum (CTmax) and
thermal sensitivity (z). Optional log-normal and two midpoint-centered
Weibull curves share those midpoint coordinates but use curve-specific
steepness scales. The package fits binomial and beta-binomial survival
counts and beta-distributed proportions, and reports Wald,
profile-likelihood, and parametric-bootstrap confidence intervals. Column
and formula interfaces support fixed effects and random intercepts,
including supplied covariance matrices for CTmax and log(z). Prediction
includes survival curves and deterministic heat-injury scenarios.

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
