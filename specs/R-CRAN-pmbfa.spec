%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  pmbfa
%global packver   0.1.9
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.9
Release:          1%{?dist}%{?buildtag}
Summary:          Parsimonious Mixtures of Bilinear Factor Analyzers

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildRequires:    R-CRAN-Rcpp >= 1.1.0
BuildRequires:    R-stats 
BuildRequires:    R-utils 
BuildRequires:    R-parallel 
Requires:         R-CRAN-Rcpp >= 1.1.0
Requires:         R-stats 
Requires:         R-utils 
Requires:         R-parallel 

%description
Fits parsimonious mixtures of normal and skewed matrix-variate bilinear
factor analyzers using an alternating expectation conditional maximization
algorithm. Provides constrained covariance models, shared initialization,
adaptive constraint selection, and factor searches for normal, skew-t,
generalized hyperbolic, normal inverse Gaussian, and variance-gamma
component distributions. The skew-t model and estimation algorithm are
described by Moore and Gallaugher (2026) <doi:10.48550/arXiv.2607.14297>.
Numerical fitting and initialization use compiled C++ while model
selection remains in R. Returned fits record original calls, elapsed
wall-clock time, convergence and numerical diagnostics.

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
