%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  CompCausal
%global packver   0.1.0.5
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0.5
Release:          1%{?dist}%{?buildtag}
Summary:          Inferring Causal Effects in Comprehensive Cohort Studies

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-utils 
BuildRequires:    R-splines 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-betareg 
BuildRequires:    R-methods 
BuildRequires:    R-CRAN-dplyr 
BuildRequires:    R-CRAN-ggplot2 
BuildRequires:    R-CRAN-MAVE 
BuildRequires:    R-CRAN-assertthat 
BuildRequires:    R-CRAN-dfoptim 
BuildRequires:    R-CRAN-ManifoldOptim 
BuildRequires:    R-CRAN-mgcv 
BuildRequires:    R-CRAN-purrr 
BuildRequires:    R-CRAN-Rcpp 
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-CRAN-matrixStats 
Requires:         R-utils 
Requires:         R-splines 
Requires:         R-stats 
Requires:         R-CRAN-betareg 
Requires:         R-methods 
Requires:         R-CRAN-dplyr 
Requires:         R-CRAN-ggplot2 
Requires:         R-CRAN-MAVE 
Requires:         R-CRAN-assertthat 
Requires:         R-CRAN-dfoptim 
Requires:         R-CRAN-ManifoldOptim 
Requires:         R-CRAN-mgcv 
Requires:         R-CRAN-purrr 
Requires:         R-CRAN-Rcpp 
Requires:         R-CRAN-rlang 
Requires:         R-CRAN-matrixStats 

%description
Implements semiparametric methods for estimating comprehensive cohort
causal effects in comprehensive cohort studies with unmeasured confounding
in the observational arm and outcomes that may be missing at random. The
package provides tools for estimating comprehensive cohort causal effects
(CCCE), randomized trial causal effects (RTCE), and patient preference
causal effects (PPCE). For methodological details, see Xu S, Nabi R,
Underwood M, Scharfstein D (2026). "Inferring Comprehensive Cohort Causal
Effects in the Presence of Unmeasured Confounding and Missing Outcomes."
<doi:10.48550/arXiv.2606.28741>.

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
