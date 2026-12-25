%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  lunarcast
%global packver   0.3.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.3.0
Release:          1%{?dist}%{?buildtag}
Summary:          Calendar Variation Models for Time Series with Moving Holidays

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.2.0
Requires:         R-core >= 4.2.0
BuildArch:        noarch
BuildRequires:    R-CRAN-ggplot2 >= 3.4.0
BuildRequires:    R-CRAN-forecast 
BuildRequires:    R-CRAN-generics 
BuildRequires:    R-grDevices 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-CRAN-ggplot2 >= 3.4.0
Requires:         R-CRAN-forecast 
Requires:         R-CRAN-generics 
Requires:         R-grDevices 
Requires:         R-stats 
Requires:         R-utils 

%description
Models and forecasts time series affected by moving holidays, whose
Gregorian dates change from year to year, such as Eid al-Fitr, Eid
al-Adha, the Chinese New Year and Easter. The holidays that affect a
series can be found automatically among the moving holidays of the
Islamic, Chinese, Korean, Vietnamese, Hindu, Hebrew and Christian
calendars, whose dates are included. Holiday effects enter through window
regressors that spread an effect over the periods in proportion to the
days of a window around the holiday, as in Bell and Hillmer (1983)
<doi:10.1080/01621459.1983.10478005>. The effects may differ between
occurrences: in a two-level model, related to the two-level calendar
variation models of Suhartono, Lee and Prastyo (2015)
<doi:10.1063/1.4937108>, the effect of the next occurrence is forecast
from the past effects. The holiday effects are combined with a regression
with autoregressive integrated moving average (ARIMA) errors, fitted with
the 'forecast' package of Hyndman and Khandakar (2008)
<doi:10.18637/jss.v027.i03>, whose trend and seasonal structure is chosen
by unit root tests and cross-validation. Monthly, quarterly, weekly, daily
and sub-daily data are supported. The classical calendar variation model
with a constant effect is included for comparison, together with tools for
rolling-origin evaluation, 'ggplot2' graphics and tidy summaries.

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
