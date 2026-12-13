%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  migraph
%global packver   2.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          2.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          Install and Learn Social Network Analysis with the 'stocnet' Packages

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-manynet >= 2.5.0
BuildRequires:    R-CRAN-autograph >= 1.3.0
BuildRequires:    R-CRAN-netrics >= 1.2.0
BuildRequires:    R-CRAN-dplyr >= 1.1.0
BuildRequires:    R-CRAN-infernet >= 0.7.0
BuildRequires:    R-CRAN-future 
BuildRequires:    R-CRAN-furrr 
BuildRequires:    R-CRAN-knitr 
BuildRequires:    R-CRAN-learnr 
Requires:         R-CRAN-manynet >= 2.5.0
Requires:         R-CRAN-autograph >= 1.3.0
Requires:         R-CRAN-netrics >= 1.2.0
Requires:         R-CRAN-dplyr >= 1.1.0
Requires:         R-CRAN-infernet >= 0.7.0
Requires:         R-CRAN-future 
Requires:         R-CRAN-furrr 
Requires:         R-CRAN-knitr 
Requires:         R-CRAN-learnr 

%description
Helps new users install, update, and learn social network analysis.
Attaching the package loads 'manynet' (network data and manipulation),
'autograph' (plots), 'netrics' (measures), and 'infernet' (tests and
models), and tells the user when newer versions of these packages are
available. It provides interactive tutorials that cover all of these
packages, and is the companion to 'Multimodal Political Networks' (2021,
ISBN:9781108985000), whose datasets it includes.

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
