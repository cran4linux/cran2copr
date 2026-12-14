%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  fetwfe
%global packver   1.57.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.57.0
Release:          1%{?dist}%{?buildtag}
Summary:          Fused Extended Two-Way Fixed Effects

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.4.0
Requires:         R-core >= 4.4.0
BuildArch:        noarch
BuildRequires:    R-CRAN-Matrix >= 1.6.0
BuildRequires:    R-CRAN-generics 
BuildRequires:    R-CRAN-glmnet 
BuildRequires:    R-CRAN-grpreg 
BuildRequires:    R-CRAN-mvtnorm 
Requires:         R-CRAN-Matrix >= 1.6.0
Requires:         R-CRAN-generics 
Requires:         R-CRAN-glmnet 
Requires:         R-CRAN-grpreg 
Requires:         R-CRAN-mvtnorm 

%description
Calculates the fused extended two-way fixed effects (FETWFE) estimator for
asymptotically unbiased and efficient estimation of
difference-in-differences in panel data with staggered treatment adoption.
This estimator eliminates bias inherent in conventional two-way fixed
effects (TWFE) estimators while using a bridge regression fusion penalty
to improve efficiency and yield valid standard errors. Also implements
extended TWFE (ETWFE) via etwfe(), bridge-penalized ETWFE via betwfe(),
and two-way fixed effects with covariates and one pooled effect per cohort
via twfeCovs(). Provides S3 classes and supports cohort and event-study
fusion structures, optional ridge stabilization, automatic covariate
centering and scaling, and overall, cohort-specific, event-study, and
simultaneous confidence intervals. Includes simulation and data-conversion
utilities, diagnostic and plotting tools, vignettes, and examples. See
Faletto (2025) (<doi:10.48550/arXiv.2312.05985>).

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
