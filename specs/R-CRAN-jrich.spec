%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  jrich
%global packver   0.60-35
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.60.35
Release:          1%{?dist}%{?buildtag}
Summary:          Jack-Knife Support for Evolutionary Distinctiveness Indices I and W

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildArch:        noarch
BuildRequires:    R-CRAN-ape 
Requires:         R-CRAN-ape 

%description
These functions calculate the taxonomic measures presented in
Miranda-Esquivel (2016). The package introduces Jack-knife resampling in
evolutionary distinctiveness prioritization analysis, as a way to evaluate
the support of the ranking in area prioritization, and the persistence of
a given area in a conservation analysis. The algorithm is described in:
Miranda-Esquivel, D (2016) <DOI:10.1007/978-3-319-22461-9_11>.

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
