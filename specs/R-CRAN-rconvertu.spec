%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  rconvertu
%global packver   1.2.4
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.2.4
Release:          1%{?dist}%{?buildtag}
Summary:          From/to Classification Converter

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.3
Requires:         R-core >= 4.3
BuildArch:        noarch
BuildRequires:    R-CRAN-jsonlite 
BuildRequires:    R-CRAN-utf8 
Requires:         R-CRAN-jsonlite 
Requires:         R-CRAN-utf8 

%description
Convert text into target classifications (e.g., ISO 3166-1) using a JSON
mapping with regular expressions. Inputs are matched in Unicode
normalization form C without outer whitespace. Provides helpers to return
the full mapping and its metadata and to validate a classification. The
bundled ISO 3166-1 mapping (alpha-2, alpha-3, and numeric codes and names
in English, French, Czech, Russian, and Chinese; the English and French
names and the codes are recognized) is shared with the 'Python' package
'pyconvertu' and the 'Stata' commands 'pyconvertu' and 'cconv'.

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
