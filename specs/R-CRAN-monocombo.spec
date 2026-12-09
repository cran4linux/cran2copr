%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  monocombo
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Mono-Combo Seamless Clinical Trial Design, Simulation, and Analysis

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildArch:        noarch
BuildRequires:    R-CRAN-mvtnorm 
BuildRequires:    R-CRAN-MASS 
Requires:         R-CRAN-mvtnorm 
Requires:         R-CRAN-MASS 

%description
Provides a unified framework for designing, simulating operating
characteristics of, and analyzing multi-arm multi-stage (MAMS) seamless
clinical trials that start with monotherapy and roll in combination
therapy mid-trial when needed. Supports binary endpoints and four design
flavors: OR-Platform (order-restricted), Platform, 2-stage MAMS, and
3-stage MAMS. Implements group-sequential efficacy and futility boundaries
using O'Brien-Fleming or Pocock alpha-spending, with strong control of the
one-sided family-wise error rate (FWER) via Dunnett-type multivariate
normal/t probability calculations. The methods build on O'Brien and
Fleming (1979) <doi:10.2307/2530245>, Magirr, Jaki and Whitehead (2012)
<doi:10.1093/biomet/ass002>, Wason, Stallard, Bowden and Jennison (2017)
<doi:10.1177/0962280214550759>, Serra, Mozgunov and Jaki (2022)
<doi:10.1002/sim.9314>, Pan, Yuan and Ye (2022)
<doi:10.51387/22-NEJSDS15>, and Kanapka and Ivanova (2023)
<doi:10.1002/sim.9767>.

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
