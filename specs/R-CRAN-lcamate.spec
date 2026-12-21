%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  lcamate
%global packver   0.1.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.1
Release:          1%{?dist}%{?buildtag}
Summary:          Matrix-Based Life Cycle Assessment

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-Matrix 
BuildRequires:    R-CRAN-jsonlite 
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-stats 
Requires:         R-utils 
Requires:         R-CRAN-Matrix 
Requires:         R-CRAN-jsonlite 
Requires:         R-CRAN-rlang 
Requires:         R-stats 

%description
Computes life cycle assessment (LCA) results with the matrix method
(Heijungs and Suh (2002) <doi:10.1007/978-94-015-9900-9>): technosphere
and biosphere matrices are built from a table of exchanges, the supply
vector is obtained by solving a sparse linear system, and inventories,
impact scores and process contributions follow from it. Monte Carlo
simulation with lognormal uncertainty is included (Heijungs and Lenzen
(2014) <doi:10.1007/s11367-014-0751-0>; Heijungs (2020)
<doi:10.1007/s11367-019-01698-4>), and data quality can be documented with
a pedigree matrix (Weidema and Wesnaes (1996)
<doi:10.1016/S0959-6526(96)00043-1>). Results are checked against
'Brightway' (Mutel (2017) <doi:10.21105/joss.00236>) and 'openLCA' on test
data. 'LCA' here means life cycle assessment, not latent class analysis.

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
