%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  fusednet
%global packver   0.2.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.1
Release:          1%{?dist}%{?buildtag}
Summary:          Fast Sparse Fused Lasso Paths for Generalised Linear and Cox Models

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildRequires:    R-CRAN-Rcpp >= 1.0.0
BuildRequires:    R-stats 
BuildRequires:    R-graphics 
BuildRequires:    R-parallel 
BuildRequires:    R-CRAN-RcppArmadillo 
Requires:         R-CRAN-Rcpp >= 1.0.0
Requires:         R-stats 
Requires:         R-graphics 
Requires:         R-parallel 

%description
Fits sparse fused lasso penalised regression models over a path of
regularisation parameters, in the style of 'glmnet'. Supported models are
linear, logistic, Poisson, negative binomial (with fixed or estimated
dispersion) and Cox proportional hazards regression (Breslow ties). The
penalty is lambda1 * sum|beta_j| + lambda2 * sum|beta_{j+1} - beta_j|. The
core solver is written in C++ (via 'Rcpp' and 'RcppArmadillo') and uses
accelerated proximal gradient descent (FISTA with adaptive restart) where
the proximal step is computed exactly in linear time with Condat's direct
total-variation algorithm, together with warm starts along the path, an
exact lambda_max computation, cross-validation, prediction and plotting.
Methods: Tibshirani et al. (2005) <doi:10.1111/j.1467-9868.2005.00490.x>,
Beck and Teboulle (2009) <doi:10.1137/080716542>, Condat (2013)
<doi:10.1109/LSP.2013.2278339>.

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
