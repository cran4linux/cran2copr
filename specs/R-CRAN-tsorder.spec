%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  tsorder
%global packver   0.1.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.1
Release:          1%{?dist}%{?buildtag}
Summary:          Order Selection for Time Series Models

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.2
Requires:         R-core >= 4.2
BuildRequires:    R-CRAN-cli >= 3.6.0
BuildRequires:    R-CRAN-ggplot2 >= 3.5.0
BuildRequires:    R-CRAN-tibble >= 3.2.0
BuildRequires:    R-CRAN-rlang >= 1.1.0
BuildRequires:    R-CRAN-generics 
Requires:         R-CRAN-cli >= 3.6.0
Requires:         R-CRAN-ggplot2 >= 3.5.0
Requires:         R-CRAN-tibble >= 3.2.0
Requires:         R-CRAN-rlang >= 1.1.0
Requires:         R-CRAN-generics 

%description
Order selection for time series models: classical information criteria
(Akaike's information criterion (AIC) and its small-sample correction
(AICc), the Bayesian information criterion (BIC), the Hannan-Quinn
criterion (HQ), Akaike's final prediction error (FPE), Parzen's criterion
autoregressive transfer function (CAT) and Rissanen's minimum description
length (MDL), over Yule-Walker, Burg or conditional least-squares fits)
side by side with the threshold ("clip") estimators of Fine and Hwang
(1979) <doi:10.1109/TAC.1979.1102041> built on studentized statistics (the
partial autocorrelation function (PACF), the autocorrelation function
(ACF) with Bartlett's standard errors, the inverse PACF, the Jirak (2012)
<doi:10.1214/11-AOS963> band, a robust PACF), plus McMillan-degree
estimators (Bauer's (2001) <doi:10.1016/S0005-1098(01)00118-2> singular
value criterion (SVC) on past-future canonical correlations, Hankel
singular-value thresholding, a sequential rank test), autoregressive
moving-average (ARMA) identification (extended sample autocorrelation
function, Hannan-Rissanen), and the order of integration by sequential
unit-root testing. All statistics run in a dependency-free Rust core.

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
