%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  rpisco
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Access and Process PISCO High-Resolution Climate Grids for Peru

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-cli 
BuildRequires:    R-CRAN-ggplot2 
BuildRequires:    R-grDevices 
BuildRequires:    R-CRAN-httr2 
BuildRequires:    R-CRAN-sf 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-terra 
BuildRequires:    R-CRAN-tibble 
BuildRequires:    R-tools 
Requires:         R-CRAN-cli 
Requires:         R-CRAN-ggplot2 
Requires:         R-grDevices 
Requires:         R-CRAN-httr2 
Requires:         R-CRAN-sf 
Requires:         R-stats 
Requires:         R-CRAN-terra 
Requires:         R-CRAN-tibble 
Requires:         R-tools 

%description
Provides programmatic access, local caching, spatial subsetting, temporal
aggregation, anomaly computation, and validation metrics for the Peruvian
Interpolated data of SENAMHI's Climatological and hydrological
Observations (PISCO) developed by SENAMHI DHI-SEH
<https://sites.google.com/view/dhi-seh/pisco>. Supports the complete PISCO
products included in its catalog: PISCOp v3.0 precipitation
<https://figshare.com/articles/dataset/High-resolution_grids_of_rainfall_for_Peru_-_PISCOp_v3_0_dataset/32411886>,
PISCOt v1.2 daily temperature and climatologies, PISCOeo_pm reference
evapotranspiration climatology, PISCO_reed v1.0 rainfall erosivity, and
PISCO_HyM GR2M and ARNOVIC streamflow with basin and river networks,
hosted on Figshare
<https://figshare.com/articles/dataset/PISCO_HyM_GR2M_v1_1/14382758> and
HydroShare. Includes optimized workflows for basin-scale extraction,
seasonal aggregations, and spatial raster and vector processing based on
'terra' and 'sf'.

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
