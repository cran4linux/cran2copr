%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  dgeecr
%global packver   0.1.4
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.4
Release:          1%{?dist}%{?buildtag}
Summary:          Access to Portuguese Education Statistics by Region (DGEEC)

License:          Apache License (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1
Requires:         R-core >= 4.1
BuildArch:        noarch
BuildRequires:    R-CRAN-httr2 >= 1.0.0
BuildRequires:    R-CRAN-dplyr 
BuildRequires:    R-CRAN-nanoparquet 
BuildRequires:    R-parallel 
BuildRequires:    R-CRAN-purrr 
BuildRequires:    R-CRAN-R6 
BuildRequires:    R-CRAN-readr 
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-CRAN-rvest 
BuildRequires:    R-CRAN-stringr 
BuildRequires:    R-CRAN-tibble 
BuildRequires:    R-CRAN-tidyr 
BuildRequires:    R-CRAN-writexl 
BuildRequires:    R-CRAN-xml2 
Requires:         R-CRAN-httr2 >= 1.0.0
Requires:         R-CRAN-dplyr 
Requires:         R-CRAN-nanoparquet 
Requires:         R-parallel 
Requires:         R-CRAN-purrr 
Requires:         R-CRAN-R6 
Requires:         R-CRAN-readr 
Requires:         R-CRAN-rlang 
Requires:         R-CRAN-rvest 
Requires:         R-CRAN-stringr 
Requires:         R-CRAN-tibble 
Requires:         R-CRAN-tidyr 
Requires:         R-CRAN-writexl 
Requires:         R-CRAN-xml2 

%description
Client for the education statistics portal of the Directorate-General for
Education and Science Statistics (DGEEC) of Portugal,
<https://estatisticas-educacao.dgeec.medu.pt/regioesemnumeros/>. Each page
of the portal is a form whose cartesian product of options is traversed
with parallel 'httr2' requests, and the returned HTML is converted into a
long table (one row per observation), covering students enrolled by school
year, region, school level, nature (public or private), gender and age
group, together with establishment, indicator and human-resource tables.
Results can be enriched with Portuguese administrative and health
divisions (ULS, NUTS and the 2024 health regions) using a linkage file
bundled with the package, and requested by name as well as by internal
code. Downloaded pages are cached on disk, so that interrupted extractions
can be resumed.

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
