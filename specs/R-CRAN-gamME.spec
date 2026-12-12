%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  gamME
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Semiparametric Generalized Additive Models with Measurement Error

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-mgcv 
BuildRequires:    R-CRAN-MASS 
BuildRequires:    R-stats 
BuildRequires:    R-graphics 
BuildRequires:    R-parallel 
BuildRequires:    R-tools 
Requires:         R-CRAN-mgcv 
Requires:         R-CRAN-MASS 
Requires:         R-stats 
Requires:         R-graphics 
Requires:         R-parallel 
Requires:         R-tools 

%description
Fits semiparametric generalized additive regression models when a
continuous predictor is subject to classical or Berkson measurement error.
The package supports Gaussian, binomial (logit and probit), Poisson,
negative binomial, and Gamma distributions for the outcome variable. The
unobserved true predictor can be modeled as Gaussian or estimated
nonparametrically via kernel or penalized-contrast deconvolution. Features
include conditional and bootstrap covariance estimation, predictions for
new subjects, predictive distributions, and recovery of the unobserved
true predictor. The methodology is based on Hattab and Ruppert (2021)
<doi:10.1007/s11222-021-10005-x> and Hattab and Ruppert (2023)
<doi:10.1111/anzs.12400>.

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
