%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  QuipuDocs
%global packver   0.3.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.3.0
Release:          1%{?dist}%{?buildtag}
Summary:          Batch Letters, Official Documents and Certificates from Templates

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-shiny >= 1.7.0
BuildRequires:    R-CRAN-gargle >= 1.7.0
BuildRequires:    R-CRAN-reticulate >= 1.41.0
BuildRequires:    R-CRAN-bslib >= 0.5.0
BuildRequires:    R-CRAN-curl 
BuildRequires:    R-CRAN-xml2 
BuildRequires:    R-CRAN-zip 
BuildRequires:    R-CRAN-readxl 
BuildRequires:    R-CRAN-googlesheets4 
BuildRequires:    R-CRAN-magick 
BuildRequires:    R-CRAN-jsonlite 
BuildRequires:    R-CRAN-DT 
BuildRequires:    R-CRAN-writexl 
BuildRequires:    R-CRAN-qrcode 
BuildRequires:    R-CRAN-processx 
BuildRequires:    R-grid 
BuildRequires:    R-grDevices 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
BuildRequires:    R-tools 
Requires:         R-CRAN-shiny >= 1.7.0
Requires:         R-CRAN-gargle >= 1.7.0
Requires:         R-CRAN-reticulate >= 1.41.0
Requires:         R-CRAN-bslib >= 0.5.0
Requires:         R-CRAN-curl 
Requires:         R-CRAN-xml2 
Requires:         R-CRAN-zip 
Requires:         R-CRAN-readxl 
Requires:         R-CRAN-googlesheets4 
Requires:         R-CRAN-magick 
Requires:         R-CRAN-jsonlite 
Requires:         R-CRAN-DT 
Requires:         R-CRAN-writexl 
Requires:         R-CRAN-qrcode 
Requires:         R-CRAN-processx 
Requires:         R-grid 
Requires:         R-grDevices 
Requires:         R-stats 
Requires:         R-utils 
Requires:         R-tools 

%description
Creates one document ('Word', PDF or image) for each row of a spreadsheet
('Excel', CSV or 'Google Sheets'). It uses 'Word' templates with {{field}}
placeholders or a background image with text placed by the user. Each
field can come from a column or be typed by hand, and fields named
{{qr_...}} become QR codes built from a column of links. A local 'Shiny'
application provides a live preview and exports the files, with QR codes
and image fields where supported.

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
