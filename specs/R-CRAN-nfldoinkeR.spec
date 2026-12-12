%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  nfldoinkeR
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Load NFL Doink Data from Off the Upright

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-nflreadr >= 1.4.0
BuildRequires:    R-CRAN-rlang >= 1.0.0
BuildRequires:    R-CRAN-jsonlite 
Requires:         R-CRAN-nflreadr >= 1.4.0
Requires:         R-CRAN-rlang >= 1.0.0
Requires:         R-CRAN-jsonlite 

%description
Loads the 'Off the Upright' database of NFL doinks (kicks that hit a
goalpost or crossbar), together with kicker and team profile tables, from
the data releases published at
<https://github.com/ke1v3y/nfldoinkeR-data>. Tables are read through
'nflreadr' and carry 'nflverse' game ids and 'GSIS' player ids so that
they can be joined to 'nflverse' schedules and players. The data are
licensed CC-BY-4.0; the package code is MIT.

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
