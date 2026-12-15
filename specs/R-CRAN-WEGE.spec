%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  WEGE
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          A Metric to Rank Locations for Biodiversity Conservation

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildArch:        noarch
BuildRequires:    R-CRAN-sf 
BuildRequires:    R-CRAN-sp 
BuildRequires:    R-CRAN-raster 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-CRAN-sf 
Requires:         R-CRAN-sp 
Requires:         R-CRAN-raster 
Requires:         R-stats 
Requires:         R-utils 

%description
Calculates the WEGE (Weighted Endemism including Global Endangerment
index) index for a particular area. Additionally it also calculates
rasters of KBA's (Key Biodiversity Area) criteria (A1a, A1b, A1e, and B1),
Weighted endemism (WE), the EDGE (Evolutionarily Distinct and Globally
Endangered) score, Evolutionary Distinctiveness (ED) and Extinction risk
(ER). Farooq, H., Azevedo, J., Belluardo F., Nanvonamuquitxo, C., Bennett,
D., Moat, J., Soares, A., Faurby, S. & Antonelli, A. (2020)
<doi:10.1101/2020.01.17.910299>.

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
