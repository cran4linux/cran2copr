%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  fasterize
%global packver   2.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          2.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          Fast Polygon to Raster Conversion

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildRequires:    R-CRAN-terra >= 1.7.46
BuildRequires:    R-CRAN-Rcpp 
BuildRequires:    R-CRAN-wk 
BuildRequires:    R-CRAN-RcppArmadillo 
Requires:         R-CRAN-terra >= 1.7.46
Requires:         R-CRAN-Rcpp 
Requires:         R-CRAN-wk 

%description
Fast rasterization of polygons to a 'terra' raster grid, in memory or
written to file in blocks. Takes any polygon geometry handled by 'wk' (or
a data frame with such a column) or a 'terra' vector. There is support for
setting the burned value, combining overlapping polygons, splitting output
into layers, and categorical output. Uses the scan line algorithm
attributed to Wylie et al. (1967) <doi:10.1145/1465611.1465619>. The
repository was originally hosted at 'GitHub' 'ecohealthalliance/fasterize'
and was migrated to 'hypertidy/fasterize' in March 2025; development
versions are on 'R-universe' <https://hypertidy.r-universe.dev/fasterize>.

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
