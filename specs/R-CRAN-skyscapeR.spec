%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  skyscapeR
%global packver   2.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          2.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          Data Analysis and Visualization for Skyscape Archaeology

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1
Requires:         R-core >= 4.1
BuildArch:        noarch
BuildRequires:    R-CRAN-oce >= 1.8.4
BuildRequires:    R-CRAN-swephR 
BuildRequires:    R-parallel 
BuildRequires:    R-methods 
BuildRequires:    R-utils 
BuildRequires:    R-tools 
BuildRequires:    R-stats 
BuildRequires:    R-graphics 
BuildRequires:    R-grDevices 
BuildRequires:    R-CRAN-zoo 
Requires:         R-CRAN-oce >= 1.8.4
Requires:         R-CRAN-swephR 
Requires:         R-parallel 
Requires:         R-methods 
Requires:         R-utils 
Requires:         R-tools 
Requires:         R-stats 
Requires:         R-graphics 
Requires:         R-grDevices 
Requires:         R-CRAN-zoo 

%description
Investigate how archaeological sites and structures relate to the
landscape and sky. Reduce field measurements, reconstruct local horizons
from surveys and elevation models, and propagate measurement uncertainty
into distributions of astronomical declination. Explore celestial
positions, visibility and seasonal events at modern and prehistoric
epochs, visualise the sky above a site horizon, and compare orientation
distributions with random or specified null models (Silva 2020
<doi:10.1016/j.jas.2020.105138>, Silva and Lomsdalen 2025
<doi:10.1007/s12520-025-02208-4>).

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
