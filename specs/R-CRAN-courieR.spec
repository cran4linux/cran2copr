%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  courieR
%global packver   0.3.3
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.3.3
Release:          1%{?dist}%{?buildtag}
Summary:          Migrate Installed R Packages Between R Versions

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildArch:        noarch
BuildRequires:    R-CRAN-processx >= 3.8.0
BuildRequires:    R-CRAN-callr >= 3.7.0
BuildRequires:    R-CRAN-cli >= 3.6.0
BuildRequires:    R-CRAN-shinyjs >= 2.1.0
BuildRequires:    R-CRAN-jsonlite >= 1.8.0
BuildRequires:    R-CRAN-shiny >= 1.8.0
BuildRequires:    R-CRAN-fs >= 1.6.0
BuildRequires:    R-CRAN-desc >= 1.4.0
BuildRequires:    R-CRAN-data.table >= 1.14.0
BuildRequires:    R-CRAN-pak >= 0.7.0
BuildRequires:    R-CRAN-bslib >= 0.7.0
BuildRequires:    R-CRAN-DT >= 0.31
BuildRequires:    R-CRAN-bsicons >= 0.1.2
BuildRequires:    R-CRAN-htmltools 
Requires:         R-CRAN-processx >= 3.8.0
Requires:         R-CRAN-callr >= 3.7.0
Requires:         R-CRAN-cli >= 3.6.0
Requires:         R-CRAN-shinyjs >= 2.1.0
Requires:         R-CRAN-jsonlite >= 1.8.0
Requires:         R-CRAN-shiny >= 1.8.0
Requires:         R-CRAN-fs >= 1.6.0
Requires:         R-CRAN-desc >= 1.4.0
Requires:         R-CRAN-data.table >= 1.14.0
Requires:         R-CRAN-pak >= 0.7.0
Requires:         R-CRAN-bslib >= 0.7.0
Requires:         R-CRAN-DT >= 0.31
Requires:         R-CRAN-bsicons >= 0.1.2
Requires:         R-CRAN-htmltools 

%description
Detects all R installations on the current machine and migrates installed
R packages between them. Provides find_routes() to discover R versions,
manifest() to scan package libraries in a child R process, inventory() to
compare two libraries, and ship() to install packages into a target R
version using 'pak'. Includes a Shiny dashboard (open_hub()) for
interactive source-to-target migration.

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
