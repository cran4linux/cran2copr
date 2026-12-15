%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  arima2
%global packver   3.5.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          3.5.0
Release:          1%{?dist}%{?buildtag}
Summary:          Likelihood Based Inference for ARIMA Modeling

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildRequires:    R-CRAN-ggplot2 
BuildRequires:    R-methods 
Requires:         R-CRAN-ggplot2 
Requires:         R-methods 

%description
Estimating and analyzing auto regressive integrated moving average (ARIMA)
models. The primary function in this package is arima(), which fits an
ARIMA model to univariate time series data using a random restart
algorithm. This approach frequently leads to models that have model
likelihood greater than or equal to that of the likelihood obtained by
fitting the same model using the arima() function from the 'stats'
package. This package enables proper optimization of model likelihoods,
which is a necessary condition for performing likelihood ratio tests. This
package relies heavily on the source code of the arima() function of the
'stats' package. This package also includes capabilities for fitting ARIMA
model for error terms in a linear model via maximizing the restricted
likelihood function (REML). For more information, please see Jesse Wheeler
and Edward L. Ionides (2025) <doi:10.1371/journal.pone.0333993>.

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
