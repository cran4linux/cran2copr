%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  RoBMA
%global packver   5.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          5.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          Robust Bayesian Meta-Analyses

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    jags-devel
BuildRequires:    R-devel >= 4.3.0
Requires:         R-core >= 4.3.0
BuildRequires:    R-CRAN-rjags >= 5.5
BuildRequires:    R-CRAN-loo >= 2.10.0
BuildRequires:    R-CRAN-Matrix >= 1.6.2
BuildRequires:    R-CRAN-BayesTools >= 0.5.0
BuildRequires:    R-CRAN-bridgesampling 
BuildRequires:    R-CRAN-MASS 
BuildRequires:    R-parallel 
BuildRequires:    R-CRAN-ps 
BuildRequires:    R-CRAN-statmod 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
BuildRequires:    R-graphics 
BuildRequires:    R-grDevices 
BuildRequires:    R-CRAN-scales 
BuildRequires:    R-CRAN-Rdpack 
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-CRAN-coda 
BuildRequires:    R-CRAN-ggplot2 
Requires:         R-CRAN-rjags >= 5.5
Requires:         R-CRAN-loo >= 2.10.0
Requires:         R-CRAN-Matrix >= 1.6.2
Requires:         R-CRAN-BayesTools >= 0.5.0
Requires:         R-CRAN-bridgesampling 
Requires:         R-CRAN-MASS 
Requires:         R-parallel 
Requires:         R-CRAN-ps 
Requires:         R-CRAN-statmod 
Requires:         R-stats 
Requires:         R-utils 
Requires:         R-graphics 
Requires:         R-grDevices 
Requires:         R-CRAN-scales 
Requires:         R-CRAN-Rdpack 
Requires:         R-CRAN-rlang 
Requires:         R-CRAN-coda 
Requires:         R-CRAN-ggplot2 

%description
A framework for Bayesian meta-analysis, including model estimation, prior
specification, model comparison, prediction, summaries, visualizations,
and diagnostics. The package fits single and model-averaged meta-analytic,
meta-regression, multilevel and multivariate, publication bias adjusted,
and generalized linear mixed models. The model-averaged meta-analytic
models combine competing models based on their predictive performance,
weight inference by posterior model probabilities, and test model
components using Bayes factors (e.g., effect vs. no effect; Bartoš et al.,
2022, <doi:10.1002/jrsm.1594>; Maier, Bartoš & Wagenmakers, 2022,
<doi:10.1037/met0000405>; Bartoš et al., 2025, <doi:10.1037/met0000737>;
Bartoš et al., 2026, <doi:10.3758/s13428-026-03023-y>). Users can specify
flexible prior distributions for effect sizes, heterogeneity, publication
bias (including selection models and PET-PEESE), and moderators.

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
