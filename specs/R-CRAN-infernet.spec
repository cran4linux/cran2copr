%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  infernet
%global packver   0.7.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.7.0
Release:          1%{?dist}%{?buildtag}
Summary:          Inferential Models for Many Different Types of Networks

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-manynet >= 2.5.0
BuildRequires:    R-CRAN-netrics >= 1.0.1
BuildRequires:    R-CRAN-future 
BuildRequires:    R-CRAN-future.apply 
BuildRequires:    R-CRAN-generics 
BuildRequires:    R-CRAN-tibble 
Requires:         R-CRAN-manynet >= 2.5.0
Requires:         R-CRAN-netrics >= 1.0.1
Requires:         R-CRAN-future 
Requires:         R-CRAN-future.apply 
Requires:         R-CRAN-generics 
Requires:         R-CRAN-tibble 

%description
Tools for testing and modelling network data. Provides conditional uniform
graph and quadratic assignment procedure tests of network statistics, and
multiple regression quadratic assignment procedure (MRQAP) models
(Krackhardt 1988 <doi:10.1016/0378-8733(88)90004-4>; Dekker, Krackhardt,
and Snijders 2007 <doi:10.1007/s11336-007-9016-1>) for a range of
families, with random and fixed effects, missing data, and cognitive
social structures. Built on the 'manynet' package, all functions operate
with matrices, edge lists, and 'igraph', 'network', and 'tidygraph'
objects, and on one-mode and two-mode (bipartite) networks.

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
