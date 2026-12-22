%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  ggforma
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Professional Graphics and Typography for 'ggplot2'

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.3.0
Requires:         R-core >= 4.3.0
BuildArch:        noarch
BuildRequires:    R-CRAN-ggplot2 >= 4.0.0
BuildRequires:    R-CRAN-systemfonts >= 1.3.3
BuildRequires:    R-CRAN-textshaping >= 1.1.0
BuildRequires:    R-CRAN-rdyncall >= 0.10.2
BuildRequires:    R-CRAN-commonmark 
BuildRequires:    R-graphics 
BuildRequires:    R-grDevices 
BuildRequires:    R-grid 
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-CRAN-S7 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-stringi 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-xml2 
Requires:         R-CRAN-ggplot2 >= 4.0.0
Requires:         R-CRAN-systemfonts >= 1.3.3
Requires:         R-CRAN-textshaping >= 1.1.0
Requires:         R-CRAN-rdyncall >= 0.10.2
Requires:         R-CRAN-commonmark 
Requires:         R-graphics 
Requires:         R-grDevices 
Requires:         R-grid 
Requires:         R-CRAN-rlang 
Requires:         R-CRAN-S7 
Requires:         R-stats 
Requires:         R-CRAN-stringi 
Requires:         R-utils 
Requires:         R-CRAN-xml2 

%description
Create multidimensional mosaic plots and Cartesian pie and ring charts.
Measure and draw styled multilingual text and mathematical annotations
with the 'grid' graphics system. Localize chart labels using contextual
dictionaries, regional number and date formats and local fonts. Separate
category identities, statistical layout and visual design.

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
