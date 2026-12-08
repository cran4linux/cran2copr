%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  sharedimp
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Shared Predictive Importance via Fold-Internal Residualization

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1
Requires:         R-core >= 4.1
BuildArch:        noarch
BuildRequires:    R-CRAN-yardstick >= 1.3.0
BuildRequires:    R-CRAN-rsample >= 1.2.0
BuildRequires:    R-CRAN-parsnip >= 1.1.0
BuildRequires:    R-CRAN-rlang >= 1.1.0
BuildRequires:    R-CRAN-ranger 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-tibble 
Requires:         R-CRAN-yardstick >= 1.3.0
Requires:         R-CRAN-rsample >= 1.2.0
Requires:         R-CRAN-parsnip >= 1.1.0
Requires:         R-CRAN-rlang >= 1.1.0
Requires:         R-CRAN-ranger 
Requires:         R-stats 
Requires:         R-CRAN-tibble 

%description
A resampling-based implementation of the linear-regression variant of
ultra-marginal feature importance (UMFI-LR; Janssen, Guan and Robeva,
2023, <https://proceedings.mlr.press/v206/janssen23a.html>) for modern
machine-learning workflows. For each anchor feature, the other predictors
are residualized on the anchor using coefficients estimated inside the
training fold only, and the out-of-sample performance of a model with the
anchor plus residualized predictors is compared, fold by fold, with a
model using the residualized predictors alone. Importance is positive when
keeping the anchor predicts better; negative values are not truncated.
Works with 'parsnip' model specifications, 'rsample' resamples and
'yardstick' metrics for regression, binary and multiclass classification,
with fixed hyperparameters and reproducible random state.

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
