%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  glazelite
%global packver   0.3.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.3.0
Release:          1%{?dist}%{?buildtag}
Summary:          Fast JSON, Plus TOML and YAML, with the 'Glaze' C++ Library

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.3.0
Requires:         R-core >= 4.3.0

%description
Reads and writes JSON with the header-only C++ library 'Glaze'
<https://github.com/stephenberry/glaze>. Provides a subset of the
'jsonlite' interface: toJSON() and fromJSON() convert between R objects
and JSON text, write_json() and read_json() work on files, and
stream_out() and stream_in() handle newline-delimited JSON. Arrays and
data frames are written to files incrementally, so that a document can be
larger than a single R string. TOML and YAML are read and written with the
same rules: fromTOML(), toTOML(), fromYAML() and toYAML() convert between
R objects and text, and readTOML(), writeTOML(), readYAML() and
writeYAML() work on files.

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
