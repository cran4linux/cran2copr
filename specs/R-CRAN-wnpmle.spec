%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  wnpmle
%global packver   0.2.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.0
Release:          1%{?dist}%{?buildtag}
Summary:          Weighted NPMLE for Competing Risks and Recurrent Events with a Competing Terminal Event

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildRequires:    R-CRAN-TMB >= 1.9.0
BuildRequires:    R-CRAN-survival 
BuildRequires:    R-methods 
BuildRequires:    R-CRAN-MASS 
BuildRequires:    R-graphics 
BuildRequires:    R-grDevices 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-RcppEigen 
Requires:         R-CRAN-TMB >= 1.9.0
Requires:         R-CRAN-survival 
Requires:         R-methods 
Requires:         R-CRAN-MASS 
Requires:         R-graphics 
Requires:         R-grDevices 
Requires:         R-utils 

%description
Provides regression modeling and prediction for the subdistribution of a
competing risk and for the marginal rate of recurrent events with a
competing terminal event, using the weighted nonparametric maximum
likelihood estimator (wNPMLE) of Bellach, Kosorok, Rüschendorf and Fine
(2019) <doi:10.1080/01621459.2017.1401540> and Bellach and Kosorok (2026)
<doi:10.48550/arXiv.2605.25934>. Two classes of transformation models are
implemented: Box-Cox transformation models and logarithmic transformation
models. These include the Fine-Gray model and the proportional means model
of Ghosh and Lin (2002) <doi:10.17615/pt0g-y207>, and extend the
transformation model framework of Zeng and Lin (2006)
<doi:10.1093/biomet/93.3.627>. Parameter estimation is performed using
automatic differentiation through the Template Model Builder (TMB)
framework. Standard errors are computed using sandwich variance estimators
that account for estimation of the inverse-probability censoring weights.
Model selection over the transformation parameter is supported by the
profile log-likelihood and Takeuchi's information criterion (TIC).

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
