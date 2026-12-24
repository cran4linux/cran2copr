%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  RcppOptimLib
%global packver   0.0.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.0.1
Release:          1%{?dist}%{?buildtag}
Summary:          An Interface to the C++ Numerical Optimization Library 'OptimLib'

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildRequires:    R-CRAN-Rcpp >= 1.0.8.3
BuildRequires:    R-CRAN-RcppArmadillo 
Requires:         R-CRAN-Rcpp >= 1.0.8.3

%description
Provides an interface from R to 'OptimLib'
<https://optimlib.readthedocs.io/>, a lightweight header-only C++ library
of numerical optimization methods for nonlinear functions, including BFGS,
L-BFGS, conjugate gradient, gradient descent, Nelder-Mead, differential
evolution and particle swarm optimization, built on the 'Armadillo' linear
algebra library. The 'OptimLib' header files (generated in header-only
mode) are shipped with this package so that other R packages can use them
by including 'RcppOptimLib' in the 'LinkingTo' field of their
'DESCRIPTION' file. Example programs demonstrate minimizing C++ objective
functions as well as plain R functions via callbacks, using 'Rcpp' and
'RcppArmadillo'.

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
