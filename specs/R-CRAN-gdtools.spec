%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  gdtools
%global packver   0.6.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.6.1
Release:          1%{?dist}%{?buildtag}
Summary:          Font Metrics and Font Management Utilities for R Graphics

License:          GPL-3 | file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    cairo-devel
BuildRequires:    freetype-devel
BuildRequires:    R-devel >= 4.0.0
Requires:         R-core >= 4.0.0
BuildRequires:    R-CRAN-systemfonts >= 1.3.1
BuildRequires:    R-CRAN-fontquiver >= 0.2.0
BuildRequires:    R-CRAN-Rcpp >= 0.12.16
BuildRequires:    R-CRAN-cli 
BuildRequires:    R-CRAN-htmltools 
BuildRequires:    R-tools 
Requires:         R-CRAN-systemfonts >= 1.3.1
Requires:         R-CRAN-fontquiver >= 0.2.0
Requires:         R-CRAN-Rcpp >= 0.12.16
Requires:         R-CRAN-cli 
Requires:         R-CRAN-htmltools 
Requires:         R-tools 

%description
Compute text metrics (width, ascent, descent), with or without kerning,
from font files with 'FreeType', independently of the active graphic
device. Font lookup is delegated to 'systemfonts'. Additional utilities
let users register 'Google Fonts', the bundled 'Liberation' fonts or the
bundled math font 'STIX Two Math', check font availability, and assemble
'htmlDependency' objects so that fonts are correctly embedded in 'Shiny'
applications, 'R Markdown' documents, and 'htmlwidgets' outputs such as
'ggiraph'.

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
