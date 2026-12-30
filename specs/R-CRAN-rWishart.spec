%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  rWishart
%global packver   0.1.2
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.2
Release:          1%{?dist}%{?buildtag}
Summary:          Random Wishart Matrix Generation

License:          GPL-2
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.3
Requires:         R-core >= 3.3
BuildArch:        noarch
BuildRequires:    R-CRAN-Matrix 
BuildRequires:    R-CRAN-MASS 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-lazyeval 
Requires:         R-CRAN-Matrix 
Requires:         R-CRAN-MASS 
Requires:         R-stats 
Requires:         R-CRAN-lazyeval 

%description
An expansion of R's 'stats' random wishart matrix generation. This package
allows the user to generate singular, Uhlig and Harald (1994)
<doi:10.1214/aos/1176325375>, and pseudo wishart, Diaz-Garcia, et
al.(1997) <doi:10.1006/jmva.1997.1689>, matrices. In addition the user can
generate wishart matrices with fractional degrees of freedom, Adhikari
(2008) <doi:10.1061/(ASCE)0733-9399(2008)134:12(1029)>, commonly used in
volatility modeling. Users can also use this package to create random
covariance matrices.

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
