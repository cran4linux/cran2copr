%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  HWInfoLSTM
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Holt-Winters Informed LSTM for Time Series Forecasting

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildArch:        noarch
BuildRequires:    R-CRAN-cli >= 3.6.0
BuildRequires:    R-CRAN-ggplot2 >= 3.4.0
BuildRequires:    R-CRAN-torch >= 0.12.0
BuildRequires:    R-CRAN-coro 
BuildRequires:    R-CRAN-forecast 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-CRAN-cli >= 3.6.0
Requires:         R-CRAN-ggplot2 >= 3.4.0
Requires:         R-CRAN-torch >= 0.12.0
Requires:         R-CRAN-coro 
Requires:         R-CRAN-forecast 
Requires:         R-stats 
Requires:         R-utils 

%description
Trains a Long Short-Term Memory (LSTM) network for univariate time series
forecasting using a composite loss function that blends the standard mean
squared error (MSE) with a loss guided by a Holt-Winters model. The
Holt-Winters model is an exponential smoothing state space model with
error, trend and seasonal components (ETS), fitted with the 'forecast'
package. It is either selected automatically by the Akaike information
criterion (AIC) or specified manually through the smoothing parameters.
The loss is (1 - lambda) * MSE(prediction, observation) + lambda *
MSE(prediction, Holt-Winters fit), where lambda is a weight between 0
(standard LSTM) and 1 (fully Holt-Winters guided). The best lambda is
chosen by the training root mean squared error (RMSE) over a user-supplied
grid, and the LSTM hyperparameters can be supplied manually or tuned by
grid search. Functions for out-of-sample forecasting, accuracy measures
and plots are provided. The methodology is motivated by hybrid forecasting
framework proposed by Yeasin and Paul (2024)
<doi:10.1007/s11227-023-05542-3>.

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
