%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  EDAC
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Estimation of Distribution Algorithms with Copulas

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildArch:        noarch
BuildRequires:    R-CRAN-EEEA 
BuildRequires:    R-CRAN-TSP 
BuildRequires:    R-CRAN-igraph 
BuildRequires:    R-CRAN-dplyr 
Requires:         R-CRAN-EEEA 
Requires:         R-CRAN-TSP 
Requires:         R-CRAN-igraph 
Requires:         R-CRAN-dplyr 

%description
Implements Copula Estimation of Distribution Algorithms (EDAC) using
bivariate Gaussian copulas with chain and tree graphical models for
continuous optimization. The implemented algorithm is described in
Salinas-Gutierrez and Hernández-Aguirre (2009)
<doi:10.1007/978-3-642-05258-3_58>.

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
