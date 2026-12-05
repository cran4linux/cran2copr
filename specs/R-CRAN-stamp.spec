%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  stamp
%global packver   0.1.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.1
Release:          1%{?dist}%{?buildtag}
Summary:          Reproducible Artifact Store with Sidecars and Version History

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1
Requires:         R-core >= 4.1
BuildArch:        noarch
BuildRequires:    R-CRAN-cli >= 3.4.1
BuildRequires:    R-CRAN-fs >= 1.5.2
BuildRequires:    R-CRAN-data.table >= 1.14.6
BuildRequires:    R-CRAN-rlang >= 1.0.6
BuildRequires:    R-CRAN-secretbase 
BuildRequires:    R-CRAN-jsonlite 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-nanoparquet 
BuildRequires:    R-CRAN-qs2 
Requires:         R-CRAN-cli >= 3.4.1
Requires:         R-CRAN-fs >= 1.5.2
Requires:         R-CRAN-data.table >= 1.14.6
Requires:         R-CRAN-rlang >= 1.0.6
Requires:         R-CRAN-secretbase 
Requires:         R-CRAN-jsonlite 
Requires:         R-utils 
Requires:         R-CRAN-nanoparquet 
Requires:         R-CRAN-qs2 

%description
Stores 'R' objects with sidecar metadata, including hashes, provenance,
and primary keys. Keeps an immutable version history and removes older
versions according to retention policies. Tracks changes and dependencies
so that analytical outputs remain traceable and reproducible across
sessions.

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
