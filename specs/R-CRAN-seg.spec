%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  seg
%global packver   0.6-0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.6.0
Release:          1%{?dist}%{?buildtag}
Summary:          Measuring Spatial Segregation

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildRequires:    R-CRAN-sf >= 1.0.24
BuildRequires:    R-CRAN-splancs 
BuildRequires:    R-graphics 
BuildRequires:    R-grDevices 
BuildRequires:    R-stats 
Requires:         R-CRAN-sf >= 1.0.24
Requires:         R-CRAN-splancs 
Requires:         R-graphics 
Requires:         R-grDevices 
Requires:         R-stats 

%description
Measuring spatial segregation. The methods implemented in this package
include White's P index (1983) <doi:10.1086/227768>, Morrill's D(adj)
(1991), Wong's D(w) and D(s) (1993) <doi:10.1080/00420989320080551>, and
Reardon and O'Sullivan's set of spatial segregation measures (2004)
<doi:10.1111/j.0081-1750.2004.00150.x>, with maps of where segregation is
strong or weak. Spatial data are handled with 'sf'.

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
