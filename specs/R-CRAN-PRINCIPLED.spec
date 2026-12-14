%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  PRINCIPLED
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Stepwise Causal Inference in Observational Healthcare Studies

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 2.10
Requires:         R-core >= 2.10
BuildArch:        noarch
BuildRequires:    R-CRAN-survey >= 4.4
BuildRequires:    R-CRAN-ggplot2 >= 3.5.0
BuildRequires:    R-CRAN-dplyr 
BuildRequires:    R-CRAN-MatchIt 
BuildRequires:    R-CRAN-MatchThem 
BuildRequires:    R-CRAN-mice 
BuildRequires:    R-CRAN-naniar 
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-CRAN-scales 
BuildRequires:    R-splines 
BuildRequires:    R-CRAN-survival 
BuildRequires:    R-CRAN-tableone 
BuildRequires:    R-CRAN-tibble 
BuildRequires:    R-CRAN-tidyr 
BuildRequires:    R-CRAN-WeightIt 
Requires:         R-CRAN-survey >= 4.4
Requires:         R-CRAN-ggplot2 >= 3.5.0
Requires:         R-CRAN-dplyr 
Requires:         R-CRAN-MatchIt 
Requires:         R-CRAN-MatchThem 
Requires:         R-CRAN-mice 
Requires:         R-CRAN-naniar 
Requires:         R-CRAN-rlang 
Requires:         R-CRAN-scales 
Requires:         R-splines 
Requires:         R-CRAN-survival 
Requires:         R-CRAN-tableone 
Requires:         R-CRAN-tibble 
Requires:         R-CRAN-tidyr 
Requires:         R-CRAN-WeightIt 

%description
Supports reproducible observational study design and analysis using the
Process guide for inferential studies using healthcare data from routine
clinical practice to evaluate causal effects of drugs (PRINCIPLED),
developed within the United States Food and Drug Administration (FDA)
Sentinel Innovation Center. Implements precision planning, covariate
balance and missingness diagnostics, and propensity score analyses
following Desai et al. (2024) <doi:10.1136/bmj-2023-076460>. Includes
matching and weighting after multiple imputation as described by Pishgar
et al. (2021) <doi:10.32614/RJ-2021-073>, generalized raking for missing
confounders as described by Williamson et al. (2026)
<doi:10.1002/sim.70366>, and plasmode simulation-based bias analysis as
described by Desai et al. (2026) <doi:10.1002/pds.70383>.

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
