%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  rccola
%global packver   1.0.2
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.0.2
Release:          1%{?dist}%{?buildtag}
Summary:          Safely Manage API Keys and Load Data from a REDCap or Other Source

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildArch:        noarch
BuildRequires:    R-CRAN-keyring >= 1.3.0
BuildRequires:    R-CRAN-redcapAPI 
BuildRequires:    R-CRAN-getPass 
BuildRequires:    R-CRAN-yaml 
Requires:         R-CRAN-keyring >= 1.3.0
Requires:         R-CRAN-redcapAPI 
Requires:         R-CRAN-getPass 
Requires:         R-CRAN-yaml 

%description
The handling of an API key (misnomer for password) for protected data can
be difficult. This package provides secure convenience functions for
entering / handling API keys and pulling data directly into memory. By
default it will load from REDCap instances, but other sources are
injectable via inversion of control.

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
