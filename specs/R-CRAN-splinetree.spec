%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  splinetree
%global packver   0.2.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.0
Release:          1%{?dist}%{?buildtag}
Summary:          Longitudinal Regression Trees and Forests

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildArch:        noarch
BuildRequires:    R-CRAN-rpart 
BuildRequires:    R-CRAN-nlme 
BuildRequires:    R-splines 
BuildRequires:    R-CRAN-mosaic 
BuildRequires:    R-CRAN-ggplot2 
BuildRequires:    R-CRAN-treeClust 
BuildRequires:    R-CRAN-mclust 
Requires:         R-CRAN-rpart 
Requires:         R-CRAN-nlme 
Requires:         R-splines 
Requires:         R-CRAN-mosaic 
Requires:         R-CRAN-ggplot2 
Requires:         R-CRAN-treeClust 
Requires:         R-CRAN-mclust 

%description
Builds regression trees and random forests for longitudinal or functional
data using a spline projection method. Implements and extends the work of
Yu and Lambert (1999) <doi:10.1080/10618600.1999.10474847>. This method
allows trees and forests to be built while considering either level and
shape or only shape of response trajectories.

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
