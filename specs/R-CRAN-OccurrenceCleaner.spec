%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  OccurrenceCleaner
%global packver   0.4.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.4.0
Release:          1%{?dist}%{?buildtag}
Summary:          Fast Quality Checks for Species Occurrence Records

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildRequires:    R-CRAN-vectra >= 0.14.1
BuildRequires:    R-graphics 
BuildRequires:    R-grDevices 
BuildRequires:    R-parallel 
BuildRequires:    R-CRAN-Rcpp 
BuildRequires:    R-tools 
BuildRequires:    R-utils 
Requires:         R-CRAN-vectra >= 0.14.1
Requires:         R-graphics 
Requires:         R-grDevices 
Requires:         R-parallel 
Requires:         R-CRAN-Rcpp 
Requires:         R-tools 
Requires:         R-utils 

%description
An extension of 'CoordinateCleaner', described in Zizka et al. (2019)
<doi:10.1111/2041-210X.13152>, tailored to large-scale species occurrence
data. Flags common problems in occurrence records, such as coordinates at
country centroids, capitals or biodiversity institutions, zero or equal
coordinates, records at sea, in the wrong country or outside the species
range, duplicates, outliers within a species, and datasets with converted
or gridded coordinates, with the test definitions and default buffers of
'CoordinateCleaner' apart from documented differences. It also reads the
quality warnings the Global Biodiversity Information Facility (GBIF)
attaches to each record, the basis of record and the establishment means,
and checks records at sea or on land against the habitat of their genus
from the Interim Register of Marine and Nonmarine Genera. Records are
flagged and kept, and users choose afterwards which flags to filter on.
Data frames of a few million records are flagged in seconds, and GBIF
snapshots of billions of records are processed by reading Parquet files in
chunks.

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
