%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  sdmxlite
%global packver   0.3.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.3.0
Release:          1%{?dist}%{?buildtag}
Summary:          Lightweight Client for 'SDMX' Web Services

License:          GPL-2
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildArch:        noarch
BuildRequires:    R-CRAN-httr2 >= 1.0.0
BuildRequires:    R-CRAN-xml2 
BuildRequires:    R-CRAN-zoo 
Requires:         R-CRAN-httr2 >= 1.0.0
Requires:         R-CRAN-xml2 
Requires:         R-CRAN-zoo 

%description
Access 'SDMX' (Statistical Data and Metadata eXchange, <https://sdmx.org>)
2.1 and 3.0 REST web services in pure R code. Dataflows, data structures,
codelists and observations are returned as plain data frames, and
observations can be converted to 'zoo' or 'xts' series. A registry of
public providers (central banks, statistical offices and international
organizations) is included. HTTP requests go through 'libcurl', so proxy
settings from the environment and authenticated proxies (basic, 'NTLM',
'Negotiate') are supported.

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
