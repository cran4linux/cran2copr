%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  GradBoostR
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Gradient Boosting, Random Forests, and Neural Networks

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildRequires:    R-CRAN-Rcpp 
BuildRequires:    R-CRAN-RcppArmadillo 
Requires:         R-CRAN-Rcpp 

%description
Provides implementations of machine-learning methods related to gradient
boosting, random forests, neural network regression, decision stumps, and
binary random forest classification. Background for gradient boosting is
provided by Friedman (2001) <doi:10.1214/aos/1013203451>, while random
forests are described by Breiman (2001) <doi:10.1023/A:1010933404324>. The
neural network functionality uses a multilayer feedforward architecture;
theoretical background for this class of networks is provided by Hornik,
Stinchcombe, and White (1989) <doi:10.1016/0893-6080(89)90020-8>. Native
code integration uses 'Rcpp' as described by Eddelbuettel and Francois
(2011) <doi:10.18637/jss.v040.i08> and 'RcppArmadillo' as described by
Eddelbuettel and Sanderson (2014) <doi:10.1016/j.csda.2013.02.005>. The
package provides a unified modelling interface, prediction functions,
cross-validation examples, and native implementations using 'Rcpp' and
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
