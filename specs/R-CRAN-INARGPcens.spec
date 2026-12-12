%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  INARGPcens
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Bayesian Estimation for Censored Generalized Poisson INAR(1)

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildArch:        noarch
BuildRequires:    R-CRAN-progress 
BuildRequires:    R-stats 
BuildRequires:    R-graphics 
Requires:         R-CRAN-progress 
Requires:         R-stats 
Requires:         R-graphics 

%description
Simulate and estimate an integer-valued autoregressive process of order
one, INAR(1), whose survival component follows a quasi-binomial
distribution and whose arrivals follow a generalized Poisson distribution,
when the observed series is right censored at a detection limit. Two
estimation strategies are provided: approximate Bayesian computation (ABC)
based on the marginal distribution, the lag-one autocorrelation and the
censoring rate, and a data-augmentation scheme that repeatedly imputes
censored values from a truncated generalized Poisson distribution and
re-estimates the parameters by conditional least squares. A Monte Carlo
driver compares both methods with the estimates obtained from the
uncensored and the censored series. The methods are described in Kumar,
Prakash and Kumar (2026) <doi:10.1080/00949655.2026.2751567>.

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
