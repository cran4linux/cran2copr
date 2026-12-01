%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  hsemx
%global packver   1.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          Extended Hierarchical Structural Equation Models via h-Likelihood

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-ggplot2 >= 3.4.0
BuildRequires:    R-CRAN-Matrix >= 1.6.0
BuildRequires:    R-CRAN-numDeriv 
BuildRequires:    R-CRAN-nlme 
BuildRequires:    R-CRAN-patchwork 
BuildRequires:    R-grid 
BuildRequires:    R-methods 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
BuildRequires:    R-parallel 
Requires:         R-CRAN-ggplot2 >= 3.4.0
Requires:         R-CRAN-Matrix >= 1.6.0
Requires:         R-CRAN-numDeriv 
Requires:         R-CRAN-nlme 
Requires:         R-CRAN-patchwork 
Requires:         R-grid 
Requires:         R-methods 
Requires:         R-stats 
Requires:         R-utils 
Requires:         R-parallel 

%description
An extended and re-engineered successor of the 'hsem' package
(hierarchical structural equation models by h-likelihood), released under
a new name because 'hsem' already exists on CRAN. It builds on the
hierarchical-likelihood structural equation model of Caraka et al. (2021)
<doi:10.3390/sym13040657> and Caraka et al. (2022)
<doi:10.3390/su14010524>, and on h-likelihood work by Caraka et al. (2020)
<doi:10.1109/ACCESS.2020.3033796> and Caraka et al. (2022)
<doi:10.1186/s40537-022-00626-y>. Fits hierarchical (multilevel)
structural equation models: systems of generalized linear mixed-effects
regressions (Gaussian, binomial, Poisson, Gamma) in which random
intercepts and random slopes of all equations are jointly distributed and
may be correlated within and across equations (unstructured, block,
diagonal, shared-factor and one-factor covariance structures), with
optional regression models for the dispersion. Estimation uses the
h-likelihood: exact maximum and restricted maximum likelihood for Gaussian
models and Laplace approximations otherwise (Lee and Nelder (1996)
<doi:10.1111/j.2517-6161.1996.tb02105.x>; Lee, Nelder and Pawitan (2006,
ISBN:9781584886310)). Average direct, indirect and total effects account
for random-slope covariances (Bauer, Preacher and Gil (2006)
<doi:10.1037/1082-989X.11.2.142>). Neural-network components (multi-layer
perceptron, residual, gated and deep-ensemble networks) can be added to
the linear predictors. Includes path diagrams with random effects,
assumption checks with simulation-based and randomized quantile residuals,
lineup tests, cluster influence, parametric bootstrap, likelihood-ratio
tests, cross-validation, Monte Carlo simulation studies with Monte Carlo
standard errors and simulation-based power analysis.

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
