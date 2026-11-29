%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  roll
%global packver   1.2.2
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.2.2
Release:          1%{?dist}%{?buildtag}
Summary:          Rolling and Expanding Statistics

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildRequires:    R-CRAN-Rcpp 
BuildRequires:    R-CRAN-RcppParallel 
BuildRequires:    R-CRAN-RcppArmadillo 
Requires:         R-CRAN-Rcpp 
Requires:         R-CRAN-RcppParallel 

%description
Fast and efficient computation of rolling and expanding statistics for
time-series data. The default algorithm in the 'roll' package is an online
algorithm that, as observations are added to and removed from a window,
updates statistics and discards observations from memory (Welford, 1962,
<doi:10.1080/00401706.1962.10490022>; West, 1979,
<doi:10.1145/359146.359153>); as a result, the amount of time to evaluate
each function is significantly shorter because the computation is
independent of the window size. In contrast, an offline algorithm requires
all observations in memory to calculate the statistic for each window, so
users can trade speed for accuracy and select the offline algorithm by
setting the online argument to FALSE. Quantiles are computed from the
inverse of the empirical distribution function with averaging at
discontinuities (Hyndman and Fan, 1996,
<doi:10.1080/00031305.1996.10473566>). Use cases include rolling summary
statistics, time-varying relationships between variables, and feature
engineering for forecasting and signal construction. The package supports
rolling and expanding windows, weights, and handling of missing values via
the min_obs, complete_obs, and na_restore arguments. The implementation
uses 'RcppParallel' to parallelize the online algorithms across columns
and the offline algorithms across windows.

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
