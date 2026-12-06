%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  skmle
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Sieve Maximum Kernel-Weighted Log-Likelihood Estimation

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1
Requires:         R-core >= 4.1
BuildRequires:    R-CRAN-dplyr 
BuildRequires:    R-CRAN-gaussquad 
BuildRequires:    R-CRAN-generics 
BuildRequires:    R-graphics 
BuildRequires:    R-CRAN-ggplot2 
BuildRequires:    R-CRAN-nleqslv 
BuildRequires:    R-CRAN-nloptr 
BuildRequires:    R-CRAN-Rcpp 
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-splines 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-survival 
BuildRequires:    R-CRAN-tibble 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-RcppArmadillo 
Requires:         R-CRAN-dplyr 
Requires:         R-CRAN-gaussquad 
Requires:         R-CRAN-generics 
Requires:         R-graphics 
Requires:         R-CRAN-ggplot2 
Requires:         R-CRAN-nleqslv 
Requires:         R-CRAN-nloptr 
Requires:         R-CRAN-Rcpp 
Requires:         R-CRAN-rlang 
Requires:         R-splines 
Requires:         R-stats 
Requires:         R-CRAN-survival 
Requires:         R-CRAN-tibble 
Requires:         R-utils 

%description
Estimation and inference when a longitudinal covariate is observed
sparsely and intermittently, at times that do not line up with the times
at which the outcome is measured.  For a survival outcome, fits the
transformed hazards family -- proportional hazards, additive hazards, and
the Box-Cox transformations between them -- by the Sieve Maximum
Kernel-weighted Log-likelihood Estimator (SMKLE) of Sun, Sun, Zhao and Cao
(2025) <doi:10.1080/01621459.2025.2476781>, with specialised kernel
estimating-equation alternatives for the proportional and additive cases.
For a longitudinal outcome recorded on its own time grid, fits generalised
linear models by the kernel-weighted estimating equations of Cao, Zeng and
Fine (2015) <doi:10.1111/rssb.12086>, with either time-invariant or
time-dependent coefficients.  Half and full kernels, data simulation, and
bandwidth selection by cross-validation are available throughout, and the
numerical routines use 'Rcpp', 'RcppArmadillo' and the 'nloptr' C API.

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
