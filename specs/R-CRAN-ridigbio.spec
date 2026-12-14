%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  ridigbio
%global packver   0.5.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.5.0
Release:          1%{?dist}%{?buildtag}
Summary:          Interface to iDigBio Specimen Data via GBIF

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildArch:        noarch
BuildRequires:    R-CRAN-rgbif >= 3.8.0
BuildRequires:    R-stats 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-plyr 
BuildRequires:    R-CRAN-leaflet 
BuildRequires:    R-CRAN-kableExtra 
BuildRequires:    R-CRAN-tidyverse 
BuildRequires:    R-CRAN-cowplot 
Requires:         R-CRAN-rgbif >= 3.8.0
Requires:         R-stats 
Requires:         R-utils 
Requires:         R-CRAN-plyr 
Requires:         R-CRAN-leaflet 
Requires:         R-CRAN-kableExtra 
Requires:         R-CRAN-tidyverse 
Requires:         R-CRAN-cowplot 

%description
An interface for searching and downloading iDigBio specimen and media
records. Records are retrieved from the Global Biodiversity Information
Facility (GBIF) through 'rgbif', limited to the iDigBio network, and
returned with iDigBio's field names as a data.frame. Other functions
return counts, summaries and field lists. iDigBio is a US project focused
on digitizing and serving museum specimen collections on the web. See
<https://www.idigbio.org> for information on iDigBio.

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
