%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  jmotif
%global packver   1.4.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.4.0
Release:          1%{?dist}%{?buildtag}
Summary:          Time Series Analysis with Symbolic Aggregate Approximation (SAX)

License:          GPL-2
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.0.0
Requires:         R-core >= 4.0.0
BuildRequires:    R-CRAN-Rcpp 
BuildRequires:    R-stats 
Requires:         R-CRAN-Rcpp 
Requires:         R-stats 

%description
Implements z-normalization and piecewise aggregate approximation (PAA) of
time series, symbolic aggregate approximation (SAX) (Lin et al. (2007)
<doi:10.1007/s10618-007-0064-z>), discord (anomaly) discovery by brute
force and by HOT-SAX (Keogh et al. (2005) <doi:10.1109/ICDM.2005.79>),
RePair grammatical inference and rare rule anomaly (RRA) discovery (Senin
et al. (2015) <doi:10.5441/002/edbt.2015.42>), and SAX-VSM, interpretable
classification with a vector space model of SAX words (Senin and Malinchik
(2013) <doi:10.1109/ICDM.2013.52>).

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
