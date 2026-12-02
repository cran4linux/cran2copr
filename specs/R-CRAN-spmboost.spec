%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  spmboost
%global packver   0.2.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.0
Release:          1%{?dist}%{?buildtag}
Summary:          Model-Based Boosting with Gaussian Process Spatial Effects

License:          GPL-2
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildArch:        noarch
BuildRequires:    R-CRAN-mboost 
BuildRequires:    R-CRAN-spmodel 
BuildRequires:    R-CRAN-sf 
BuildRequires:    R-CRAN-spatialsample 
BuildRequires:    R-parallel 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
BuildRequires:    R-graphics 
Requires:         R-CRAN-mboost 
Requires:         R-CRAN-spmodel 
Requires:         R-CRAN-sf 
Requires:         R-CRAN-spatialsample 
Requires:         R-parallel 
Requires:         R-stats 
Requires:         R-utils 
Requires:         R-graphics 

%description
Componentwise gradient boosting for point-referenced spatial data,
extending 'mboost'. In every boosting iteration, a Gaussian process
spatial effect is re-estimated by (restricted) maximum likelihood with
'spmodel', and the base-learners are fitted to the residual after removing
it. Predictions at new locations are obtained by kriging. A threshold on
the spatial share of the residual variance allows the spatial effect to be
dropped when it is negligible. Includes spatial and random
cross-validation for choosing the number of boosting iterations.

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
