%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  pastclim
%global packver   2.3.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          2.3.0
Release:          1%{?dist}%{?buildtag}
Summary:          Manipulate Time Series of Climate Reconstructions

License:          CC BY 4.0
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.0.0
Requires:         R-core >= 4.0.0
BuildArch:        noarch
BuildRequires:    R-CRAN-curl >= 6.0.0
BuildRequires:    R-CRAN-terra >= 1.9.1
BuildRequires:    R-CRAN-FNN 
BuildRequires:    R-CRAN-lubridate 
BuildRequires:    R-CRAN-gstat 
BuildRequires:    R-methods 
BuildRequires:    R-CRAN-ncdf4 
BuildRequires:    R-parallel 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-xml2 
BuildRequires:    R-CRAN-sf 
Requires:         R-CRAN-curl >= 6.0.0
Requires:         R-CRAN-terra >= 1.9.1
Requires:         R-CRAN-FNN 
Requires:         R-CRAN-lubridate 
Requires:         R-CRAN-gstat 
Requires:         R-methods 
Requires:         R-CRAN-ncdf4 
Requires:         R-parallel 
Requires:         R-utils 
Requires:         R-CRAN-xml2 
Requires:         R-CRAN-sf 

%description
Methods to easily extract and manipulate climate reconstructions for
ecological and anthropological analyses, as described in Leonardi et al.
(2023) <doi:10.1111/ecog.06481>. The package includes datasets of
palaeoclimate reconstructions, present observations, and future
projections from multiple climate models.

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
