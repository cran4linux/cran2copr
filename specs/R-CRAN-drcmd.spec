%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  drcmd
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Doubly-Robust Causal Inference with Missing Data

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildArch:        noarch
BuildRequires:    R-CRAN-SuperLearner 
BuildRequires:    R-CRAN-ggplot2 
Requires:         R-CRAN-SuperLearner 
Requires:         R-CRAN-ggplot2 

%description
Doubly-robust estimation of counterfactual means and average treatment
effects for binary point treatments when outcomes, treatments, or
covariates are incompletely observed, with risk ratios and odds ratios
available for binary outcomes. Identification relies on consistency,
conditional treatment exchangeability, treatment positivity, and
independence of the complete-case indicator and partially observed
variables conditional on fully observed variables, with positive
complete-case probabilities. Missing-data methods follow the
semiparametric framework described by Tsiatis (2006)
<doi:10.1007/0-387-37345-4>. Nuisance functions are estimated using
'SuperLearner' with user-specified libraries and optional cross-fitting.
Known complete-case probabilities can be supplied for two-phase sampling
designs, and fully observed auxiliary variables can be included in the
missingness and augmentation regressions.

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
