%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  MAd
%global packver   0.8-4
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.8.4
Release:          1%{?dist}%{?buildtag}
Summary:          Meta-Analysis with Mean Differences

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildArch:        noarch

%description
Functions for conducting a meta-analysis with mean differences data
following recommended procedures in The Handbook of Research Synthesis and
Meta-Analysis (Cooper, Hedges, & Valentine, 2009), including automated
within-study aggregation of dependent effect sizes via Borenstein, Hedges,
Higgins, and Rothstein (2009) and Gleser and Olkin (1994, 2009) methods,
fixed- and random-effects omnibus models, categorical and continuous
moderator analyses, and meta-regression plots. Companion interactive
courses and the point-and-click 'InPress' Quarto manuscript and
meta-analysis studio are available at <https://acdelre.com/inpress.html>
and <https://acdelre.com/meta-analysis.html>.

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
