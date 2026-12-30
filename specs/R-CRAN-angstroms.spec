%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  angstroms
%global packver   0.0.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.0.1
Release:          1%{?dist}%{?buildtag}
Summary:          Tools for 'ROMS' the Regional Ocean Modeling System

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.3.0
Requires:         R-core >= 3.3.0
BuildArch:        noarch
BuildRequires:    R-CRAN-raster 
BuildRequires:    R-CRAN-nabor 
BuildRequires:    R-CRAN-ncdf4 
BuildRequires:    R-CRAN-proj4 
BuildRequires:    R-CRAN-sp 
BuildRequires:    R-CRAN-spbabel 
Requires:         R-CRAN-raster 
Requires:         R-CRAN-nabor 
Requires:         R-CRAN-ncdf4 
Requires:         R-CRAN-proj4 
Requires:         R-CRAN-sp 
Requires:         R-CRAN-spbabel 

%description
Helper functions for working with Regional Ocean Modeling System 'ROMS'
output. See <https://www.myroms.org/> for more information about 'ROMS'.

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
