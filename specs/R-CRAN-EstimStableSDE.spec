%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  EstimStableSDE
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Estimation for Stable-Driven Stochastic Differential Equations

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildArch:        noarch
BuildRequires:    R-CRAN-stabledist 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-CRAN-stabledist 
Requires:         R-stats 
Requires:         R-utils 

%description
Simulation and nonparametric estimation for stochastic differential
equations (SDEs) driven by an alpha-stable Levy process and observed at
discrete times. The package provides an Euler scheme for the simulation of
trajectories, a recursive kernel estimator of the drift coefficient
together with the Nadaraya-Watson estimator as a benchmark, and
regression-type estimators of the parameters of the stable noise
(stability index, skewness and scale) based on the empirical
characteristic function of the Euler residuals or on a recursive kernel
estimate of it. Functions for Monte Carlo studies of the estimation errors
are also included.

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
