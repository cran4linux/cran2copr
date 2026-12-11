%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  shadshiny
%global packver   0.4.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.4.0
Release:          1%{?dist}%{?buildtag}
Summary:          'shadcn/ui' Components for 'Shiny'

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-shiny >= 1.8.0
BuildRequires:    R-CRAN-htmltools >= 0.5.7
BuildRequires:    R-CRAN-jsonlite 
Requires:         R-CRAN-shiny >= 1.8.0
Requires:         R-CRAN-htmltools >= 0.5.7
Requires:         R-CRAN-jsonlite 

%description
A broad, experimental reimplementation of the 'shadcn/ui' design system
for 'Shiny' applications. It provides 73 accessible, themeable components,
written in plain CSS and JavaScript with no front-end framework and
wrapped as R functions with 'Shiny' input bindings. They include field
composition primitives, a data table, a questionnaire workflow, layout and
page-shell primitives, dashboard value boxes, sparklines and chart
theming, keyboard, code, scroll and shimmer utilities, a server-side form
validator, custom and registry-imported themes, and a streaming chat
module. The components coexist with 'Bootstrap 5' and 'bslib', and follow
their dark mode automatically.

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
