%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  betascoreBP
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Robust Breusch-Pagan and Koenker Tests for Heteroscedasticity

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildArch:        noarch
BuildRequires:    R-stats 
BuildRequires:    R-graphics 
Requires:         R-stats 
Requires:         R-graphics 

%description
Robust versions of the Breusch-Pagan and Koenker tests for
heteroscedasticity in linear regression models, based on the restricted
minimum density power divergence estimator. A tuning parameter beta >= 0
balances robustness and efficiency, the value beta = 0 giving the
classical tests. Three test-statistics are provided, the Breusch-Pagan
beta-score statistic, the Koenker beta-score statistic and an
orthogonalized version of the latter, which has the asymptotic chi-square
distribution under the null hypothesis for a general error distribution.
The estimating equations may have several solutions, so the estimator is
computed from several starting values and the test-statistics can be
traced as functions of beta. The methods are described in Martin (2023)
<doi:10.48550/arXiv.2301.07245>.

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
