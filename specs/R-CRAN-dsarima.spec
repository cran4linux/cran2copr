%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  dsarima
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Double Seasonal ARIMA Models by Conditional Least Squares

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.0.0
Requires:         R-core >= 4.0.0
BuildRequires:    R-CRAN-ggplot2 >= 3.4.0
BuildRequires:    R-CRAN-Rcpp >= 1.0.10
BuildRequires:    R-CRAN-generics 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-tibble 
BuildRequires:    R-utils 
Requires:         R-CRAN-ggplot2 >= 3.4.0
Requires:         R-CRAN-Rcpp >= 1.0.10
Requires:         R-CRAN-generics 
Requires:         R-stats 
Requires:         R-CRAN-tibble 
Requires:         R-utils 

%description
Box-Jenkins modelling of time series with two or more nested seasonal
cycles, such as hourly data with a daily and a weekly cycle, with
multiplicative seasonal ARIMA models (Taylor, 2003)
<doi:10.1057/palgrave.jors.2601589>, following the methodology of Box,
Jenkins, Reinsel and Ljung (2015, ISBN:978-1-118-67502-1). Parameters are
estimated by conditional least squares: the residual recursion and its
exact Jacobian are computed in compiled code over the non-zero lags only
and minimised by the Levenberg-Marquardt algorithm, so that models with
seasonal periods of several hundred observations are fitted in
milliseconds. Results can be printed as a classic Box-Jenkins report with
t tests, AIC and SBC, correlations of the estimates, Ljung-Box and
normality tests and the fitted model written out as one explicit equation,
or as a 'LaTeX' equation and tables for manuscripts. The package also
provides identification tools (sample and theoretical autocorrelations at
the seasonal and satellite lags, seasonal strength from a multiple
seasonal decomposition), automatic modelling with an exhaustive order
search, overfitting checks, regression with seasonal ARIMA errors, subset
models, forecasting with prediction intervals, simulation, 'ggplot2'
graphics, tidy summaries and example data sets with daily and weekly
seasonality.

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
