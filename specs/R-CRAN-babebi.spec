%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  babebi
%global packver   1.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          Bayesian Estimation and Validation for Small-N Designs with Rater Bias

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-stats 
BuildRequires:    R-graphics 
Requires:         R-stats 
Requires:         R-graphics 

%description
Analyses complete two-time, two-rater repeated-measures designs. The
original workflow uses a normal approximation to the posterior of a
change-score regression with plug-in residual variance, a Bayesian
information criterion (BIC) approximation to a Bayes factor, and a
simplified Monte Carlo simulation. The extended workflow provides
bivariate Gaussian change-score models with four covariance structures,
exact conjugate posterior distributions under model-specific reference or
proper priors, and posterior and predictive contrasts. Proper priors
enable marginal likelihoods, Bayes factors and prior sensitivity analyses.
Agreement analysis distinguishes mean discrepancies from individual
predictive agreement. The package includes comparative simulation studies,
empirical plug-in scenarios, Monte Carlo standard errors and
simulation-based calibration. A hierarchical cumulative probit model
supports ordinal outcomes using Gibbs sampling and convergence
diagnostics. The original methods remain available for reproduction of
Gianeselli, Bosco and Basso (2026) <doi:10.1177/01466216261465754>. See
Morris, White and Crowther (2019) <doi:10.1002/sim.8086> for simulation
design and Albert and Chib (1993) <doi:10.1080/01621459.1993.10476321> for
latent Gaussian augmentation.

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
