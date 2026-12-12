%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  CohortHonestDiD
%global packver   1.1.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.1.1
Release:          1%{?dist}%{?buildtag}
Summary:          Cohort-Anchored 'HonestDiD' Sensitivity Analysis for Staggered Adoption

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-withr >= 3.0.0
BuildRequires:    R-CRAN-ggplot2 
BuildRequires:    R-grid 
BuildRequires:    R-CRAN-Matrix 
BuildRequires:    R-parallel 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-Rglpk 
BuildRequires:    R-CRAN-lpSolveAPI 
BuildRequires:    R-CRAN-mvtnorm 
BuildRequires:    R-CRAN-TruncatedNormal 
BuildRequires:    R-CRAN-pracma 
BuildRequires:    R-CRAN-purrr 
BuildRequires:    R-CRAN-matrixStats 
BuildRequires:    R-CRAN-tibble 
BuildRequires:    R-CRAN-rlang 
Requires:         R-CRAN-withr >= 3.0.0
Requires:         R-CRAN-ggplot2 
Requires:         R-grid 
Requires:         R-CRAN-Matrix 
Requires:         R-parallel 
Requires:         R-stats 
Requires:         R-utils 
Requires:         R-CRAN-Rglpk 
Requires:         R-CRAN-lpSolveAPI 
Requires:         R-CRAN-mvtnorm 
Requires:         R-CRAN-TruncatedNormal 
Requires:         R-CRAN-pracma 
Requires:         R-CRAN-purrr 
Requires:         R-CRAN-matrixStats 
Requires:         R-CRAN-tibble 
Requires:         R-CRAN-rlang 

%description
Performs cohort-anchored sensitivity analysis for
difference-in-differences designs with staggered adoption, as proposed by
Liu (2026) "Cohort-Anchored HonestDiD" <doi:10.48550/arXiv.2509.01829>.
The restrictions of Rambachan and Roth (2023) <doi:10.1093/restud/rdad018>
are placed on each cohort's block bias, its untreated trend relative to
the cohort's comparison group at adoption, and a known linear map carries
block biases into the biases of the estimated coefficients. Estimates
imputation and Callaway-Sant'Anna cohort-period effects with their joint
covariance. Provides relative-magnitude and smoothness restrictions,
conditional and conditional least-favorable confidence sets, fixed-length
intervals, and aggregate benchmarks.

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
