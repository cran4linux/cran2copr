%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  addr
%global packver   2.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          2.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Clean, Parse, Harmonize, Match, and Locate Messy Real-World US Addresses

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.2.0
Requires:         R-core >= 4.2.0
BuildRequires:    R-CRAN-stow >= 0.3.0
BuildRequires:    R-CRAN-digest 
BuildRequires:    R-CRAN-nanoparquet 
BuildRequires:    R-CRAN-s2 
BuildRequires:    R-CRAN-S7 
BuildRequires:    R-CRAN-stringdist 
BuildRequires:    R-CRAN-tibble 
BuildRequires:    R-CRAN-vctrs 
Requires:         R-CRAN-stow >= 0.3.0
Requires:         R-CRAN-digest 
Requires:         R-CRAN-nanoparquet 
Requires:         R-CRAN-s2 
Requires:         R-CRAN-S7 
Requires:         R-CRAN-stringdist 
Requires:         R-CRAN-tibble 
Requires:         R-CRAN-vctrs 

%description
Cleans, parses, standardizes, matches, and locates United States
addresses. Uses the bundled 'usaddress' Rust library
<https://github.com/boydjohnson/usaddress-rs> to tag address components
and construct typed vectors for address numbers, streets, and places.
Supports staged exact and fuzzy matching, joins to reference address
tables, and address-point matching with the National Address Database.
Estimates geographic coordinates by interpolating along Census TIGER/Line
street address ranges. Address vectors can be used as data-frame columns
with standard R tools.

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
