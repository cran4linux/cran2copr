%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  dflimit
%global packver   0.4.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.4.0
Release:          1%{?dist}%{?buildtag}
Summary:          Exact Limiting Distribution of the Dickey-Fuller t-Ratio

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0

%description
The distribution function, density, quantiles and moments of the limits of
the Dickey-Fuller t-ratios under local alternatives are computed for the
regression without deterministic terms, with an intercept, and with an
intercept and a trend, with a zero, a fixed or a stationary initial
observation, and for the t-ratio centred at a local null value. Also
covered are the trend case of Elliott, Rothenberg and Stock (1996)
<doi:10.2307/2171846>, with the data detrended by generalized least
squares (GLS); the ADFmax statistic of Leybourne (1995)
<doi:10.1111/j.1468-0084.1995.tb00040.x>, the larger of the t-ratios of
the forward and the reverse regression; and the probabilities of regions
of the limit experiment and its asymptotic power envelope. The values come
from the exact representations of Bao, Broda and Kan (2026)
<https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7725619>, "The Exact
Limiting Distribution of the Dickey-Fuller t-Ratio and Some Related
Statistics", evaluated by a multithreaded engine written in 'C'.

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
