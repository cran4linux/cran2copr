%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  cnmarket
%global packver   0.3.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.3.0
Release:          1%{?dist}%{?buildtag}
Summary:          A-Share Regime-Aware Market Data

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1
Requires:         R-core >= 4.1
BuildArch:        noarch
BuildRequires:    R-CRAN-httr2 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-tibble 
BuildRequires:    R-tools 
Requires:         R-CRAN-httr2 
Requires:         R-stats 
Requires:         R-CRAN-tibble 
Requires:         R-tools 

%description
Provides access to A-share (Mainland China) market data through the
'Tushare' API and the public 'Tencent' endpoint. Unlike general-purpose
market-data packages, it is aware of the A-share trading regime: it
derives daily price limits from the board (Main Board 10 percent, STAR
Market and ChiNext 20 percent, Beijing Stock Exchange 30 percent) and ST
status (5 percent), tags limit-up, limit-down and trading-halt
(suspension) days, computes the next date a position can be sold under the
T+1 rule, and supports forward and backward price adjustment (qfq / hfq)
from adjustment factors. It also provides a non-seasonal ARIMA forecaster
and an institution-aware multi-factor screening tool that filters by
board, limit, streak and T+1 risk in addition to standard technical
factors (moving averages, average true range, volume ratio, volatility),
with an optional forecast-ahead pass. Every request is cached on disk for
offline reuse and rate-limit friendliness.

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
