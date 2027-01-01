%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  catmech
%global packver   1.0.2
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.0.2
Release:          1%{?dist}%{?buildtag}
Summary:          Auditable Model-Based Imputation and Category Sensitivity

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildRequires:    R-CRAN-mice >= 3.16.0
BuildRequires:    R-CRAN-pan >= 2.0
BuildRequires:    R-CRAN-Rcpp 
BuildRequires:    R-CRAN-digest 
BuildRequires:    R-graphics 
BuildRequires:    R-grDevices 
BuildRequires:    R-CRAN-jsonlite 
BuildRequires:    R-parallel 
BuildRequires:    R-CRAN-posterior 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-survival 
BuildRequires:    R-CRAN-truncnorm 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-yaml 
BuildRequires:    R-CRAN-RcppArmadillo 
Requires:         R-CRAN-mice >= 3.16.0
Requires:         R-CRAN-pan >= 2.0
Requires:         R-CRAN-Rcpp 
Requires:         R-CRAN-digest 
Requires:         R-graphics 
Requires:         R-grDevices 
Requires:         R-CRAN-jsonlite 
Requires:         R-parallel 
Requires:         R-CRAN-posterior 
Requires:         R-stats 
Requires:         R-CRAN-survival 
Requires:         R-CRAN-truncnorm 
Requires:         R-utils 
Requires:         R-CRAN-yaml 

%description
Auditable completion of a continuous measurement using Gaussian models,
predictive mean matching, an explicitly measured internal reference
subset, or a reference-calibrated contamination model of the recorded
values. Supports flag masking, optional exact or fallible interval
categories, posterior draws and per-record corruption probabilities,
convergence and donor-support diagnostics, reference hold-out checks,
finite-scenario sensitivity comparisons and 'mice' analysis adapters.
Retains a separate retain-or-replace sensitivity engine. Implements
multiple-imputation combining rules and finite-sample degrees of freedom
following Rubin (1987) <doi:10.1002/9780470316696> and Barnard and Rubin
(1999) <doi:10.1093/biomet/86.4.948>, and an unvalidated audit-size
planning aid based on the two-phase sampling theory of Neyman (1938)
<doi:10.1080/01621459.1938.10503378>. Does not identify measurement error
without assumptions or reference information, or guarantee coverage under
misspecification.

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
