%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  binequality
%global packver   1.0.4
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.0.4
Release:          1%{?dist}%{?buildtag}
Summary:          Methods for Analyzing Binned Income Data

License:          GPL (>= 3.0)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 2.10
Requires:         R-core >= 2.10
BuildArch:        noarch
BuildRequires:    R-CRAN-gamlss.dist >= 4.3.0
BuildRequires:    R-CRAN-gamlss >= 4.2.7
BuildRequires:    R-CRAN-gamlss.cens >= 4.2.7
BuildRequires:    R-CRAN-survival >= 2.37.7
BuildRequires:    R-CRAN-ineq >= 0.2.11
Requires:         R-CRAN-gamlss.dist >= 4.3.0
Requires:         R-CRAN-gamlss >= 4.2.7
Requires:         R-CRAN-gamlss.cens >= 4.2.7
Requires:         R-CRAN-survival >= 2.37.7
Requires:         R-CRAN-ineq >= 0.2.11

%description
Methods for model selection, model averaging, and calculating metrics,
such as the Gini, Theil, Mean Log Deviation, etc, on binned income data
where the topmost bin is right-censored.  We provide both a non-parametric
method, termed the bounded midpoint estimator (BME), which assigns cases
to their bin midpoints; except for the censored bins, where cases are
assigned to an income estimated by fitting a Pareto distribution. Because
the usual Pareto estimate can be inaccurate or undefined, especially in
small samples, we implement a bounded Pareto estimate that yields much
better results.  We also provide a parametric approach, which fits
distributions from the generalized beta (GB) family. Because some GB
distributions can have poor fit or undefined estimates, we fit 10
GB-family distributions and use multimodel inference to obtain definite
estimates from the best-fitting distributions. We also provide binned
income data from all United States of America school districts, counties,
and states.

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
