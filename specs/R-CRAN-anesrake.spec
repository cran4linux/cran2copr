%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  anesrake
%global packver   0.80
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.80
Release:          1%{?dist}%{?buildtag}
Summary:          ANES Raking Implementation

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildArch:        noarch
BuildRequires:    R-CRAN-Hmisc 
BuildRequires:    R-CRAN-weights 
Requires:         R-CRAN-Hmisc 
Requires:         R-CRAN-weights 

%description
Provides a comprehensive system for selecting variables and weighting data
to match the specifications of the American National Election Studies. The
package includes methods for identifying discrepant variables, raking
data, and assessing the effects of the raking algorithm. It also allows
automated re-raking if target variables fall outside identified bounds and
allows greater user specification than other available raking algorithms.
A variety of simple weighted statistics that were previously in this
package (version .55 and earlier) have been moved to the package
'weights.'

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
