%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  OWEAdesign
%global packver   0.6.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.6.1
Release:          1%{?dist}%{?buildtag}
Summary:          Optimal Weights Exchange Algorithm for Approximate Optimal Designs

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildRequires:    R-CRAN-Rcpp 
BuildRequires:    R-graphics 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-RcppArmadillo 
Requires:         R-CRAN-Rcpp 
Requires:         R-graphics 
Requires:         R-stats 

%description
Finds D- and A-optimal approximate designs for linear, nonlinear and
generalized linear models using the Optimal Weights Exchange Algorithm
(OWEA) of Yang, Biedermann and Tang (2013)
<doi:10.1080/01621459.2013.806268>. The model enters the algorithm through
a single per-point function returning EITHER the information vector f(x,
theta) (per-point information matrix = f f', the fast path) OR the full
k-by-k information matrix at x (the general path). A single 'C++' core
('RcppArmadillo') handles both representations. Supports D- and
A-optimality, general differentiable functions g(theta) of the parameters,
multistage designs that augment an existing design, sequential
(coarse-to-fine) grid search or a grid-free search over continuous
covariates, and optional merging of neighbouring support points. Also
provides exact (integer-run) designs, maximum-likelihood estimation of the
model parameters from an observed data set, simulation studies, and a
point-and-click 'shiny' app.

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
