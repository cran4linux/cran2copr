%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  dbVisuals
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Database-Powered Visualizations for Tabular Data

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-callr >= 3.7.0
BuildRequires:    R-CRAN-jsonlite >= 1.8.0
BuildRequires:    R-CRAN-htmlwidgets >= 1.5.4
BuildRequires:    R-CRAN-DBI >= 1.1.0
BuildRequires:    R-CRAN-htmltools >= 0.5.0
BuildRequires:    R-CRAN-httpuv 
BuildRequires:    R-CRAN-openssl 
BuildRequires:    R-CRAN-base64enc 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-CRAN-callr >= 3.7.0
Requires:         R-CRAN-jsonlite >= 1.8.0
Requires:         R-CRAN-htmlwidgets >= 1.5.4
Requires:         R-CRAN-DBI >= 1.1.0
Requires:         R-CRAN-htmltools >= 0.5.0
Requires:         R-CRAN-httpuv 
Requires:         R-CRAN-openssl 
Requires:         R-CRAN-base64enc 
Requires:         R-stats 
Requires:         R-utils 

%description
Interactive, linked visualizations of tabular data held in 'DuckDB'
databases and data files, including spatial data such as 'GiottoDB'
spatial omics datasets. A browser workspace built on 'SQL Rooms' creates
and links maps, tables and charts without code, and an 'htmlwidgets'
viewer combines 'Mosaic' views and 'deck.gl' layers over one 'DuckDB-WASM'
instance and one selection, so a brush in any view filters the others.
Results of queries on a 'DuckDB' connection reach the browser as 'Arrow'
data written by 'DuckDB', without materialising the rows in R. Complements
the 'rDeckgl' and 'rMosaic' packages. Both browser components load
'DuckDB-WASM' from a public content delivery network, so using them
requires internet access.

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
