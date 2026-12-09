%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  TALBAS
%global packver   0.0.0.2
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.0.0.2
Release:          1%{?dist}%{?buildtag}
Summary:          Sorption and Desorption Isotherms with Probabilistic Inference

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildRequires:    R-CRAN-ggplot2 >= 4.0.0
BuildRequires:    R-CRAN-Rcpp >= 1.0.12
BuildRequires:    R-grDevices 
BuildRequires:    R-graphics 
BuildRequires:    R-grid 
BuildRequires:    R-parallel 
BuildRequires:    R-CRAN-posterior 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-RcppEigen 
Requires:         R-CRAN-ggplot2 >= 4.0.0
Requires:         R-CRAN-Rcpp >= 1.0.12
Requires:         R-grDevices 
Requires:         R-graphics 
Requires:         R-grid 
Requires:         R-parallel 
Requires:         R-CRAN-posterior 
Requires:         R-stats 
Requires:         R-utils 

%description
Fits sorption and desorption isotherms (Freundlich, Sibbesen, Langmuir,
Toth and others) to batch equilibrium experiments by solving the mass
balance for the equilibrium concentration, with a choice of error model.
It tests whether the isotherm exponent is shared between the sorption and
desorption branches and between soils, by likelihood-ratio tests,
information criteria and hierarchical Bayesian models sampled with a
built-in No-U-Turn sampler (Hoffman and Gelman, 2014,
<https://jmlr.org/papers/v15/hoffman14a.html>). It also provides data
quality checks, regression diagnostics, profile-likelihood and bootstrap
intervals, buffer capacity and sorption at chosen concentrations,
parameter stability, figures and export of results.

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
