%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  laridae
%global packver   0.1.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.1
Release:          1%{?dist}%{?buildtag}
Summary:          Constrained Triangulation and Meshing with CGAL

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildRequires:    R-CRAN-Rcpp 
BuildRequires:    R-CRAN-cpp11 
BuildRequires:    R-CRAN-RcppCGAL 
BuildRequires:    R-CRAN-BH 
Requires:         R-CRAN-Rcpp 

%description
A persistent constrained Delaunay triangulation handle backed by the
'CGAL' (Computational Geometry Algorithms Library) classes
'Constrained_triangulation_plus_2' and 'Delaunay_mesher_2' (The CGAL
Project (2026) <https://doc.cgal.org/6.2.1/Manual/packages.html>). Points
and constraint segments can be inserted and removed at any time, crossing
constraints are resolved by inserting the crossing, and the mesh can be
refined by minimum angle, maximum area, or a sizing field that varies with
position. Input and output follow the vertices / segments / triangles
contract shared with 'cdtr', including per-triangle constraint depth.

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
