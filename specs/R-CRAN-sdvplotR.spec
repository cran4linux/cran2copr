%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  sdvplotR
%global packver   0.3.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.3.0
Release:          1%{?dist}%{?buildtag}
Summary:          Sports Team Logo Plots in 'ggplot2', 'gt' and 'reactable'

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-ggplot2 >= 4.0.0
BuildRequires:    R-CRAN-cli >= 3.0.0
BuildRequires:    R-CRAN-glue >= 1.4.0
BuildRequires:    R-CRAN-ggpath >= 1.1.0
BuildRequires:    R-CRAN-scales >= 1.1.0
BuildRequires:    R-CRAN-dplyr >= 1.0.0
BuildRequires:    R-CRAN-rlang >= 1.0.0
BuildRequires:    R-CRAN-fontawesome >= 0.5.3
BuildRequires:    R-CRAN-S7 >= 0.2.0
BuildRequires:    R-CRAN-gt >= 0.10.0
BuildRequires:    R-CRAN-base64enc 
BuildRequires:    R-CRAN-commonmark 
BuildRequires:    R-grDevices 
BuildRequires:    R-grid 
BuildRequires:    R-CRAN-htmltools 
BuildRequires:    R-CRAN-jsonlite 
BuildRequires:    R-CRAN-magick 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-tidyselect 
BuildRequires:    R-tools 
BuildRequires:    R-utils 
Requires:         R-CRAN-ggplot2 >= 4.0.0
Requires:         R-CRAN-cli >= 3.0.0
Requires:         R-CRAN-glue >= 1.4.0
Requires:         R-CRAN-ggpath >= 1.1.0
Requires:         R-CRAN-scales >= 1.1.0
Requires:         R-CRAN-dplyr >= 1.0.0
Requires:         R-CRAN-rlang >= 1.0.0
Requires:         R-CRAN-fontawesome >= 0.5.3
Requires:         R-CRAN-S7 >= 0.2.0
Requires:         R-CRAN-gt >= 0.10.0
Requires:         R-CRAN-base64enc 
Requires:         R-CRAN-commonmark 
Requires:         R-grDevices 
Requires:         R-grid 
Requires:         R-CRAN-htmltools 
Requires:         R-CRAN-jsonlite 
Requires:         R-CRAN-magick 
Requires:         R-stats 
Requires:         R-CRAN-tidyselect 
Requires:         R-tools 
Requires:         R-utils 

%description
Sports team logos, word marks, player head shots and team colors are drawn
in 'ggplot2' plots, 'gt' and 'reactable' tables, and interactive 'plotly',
'ggiraph' and 'leaflet' charts and maps. The functions cover the 70
leagues of the 'SportsDataverse' team index, including the National
Football League, National Basketball Association, Women's National
Basketball Association, Major League Baseball, National Hockey League,
college football and basketball, and soccer. Images can be drawn as plot
layers, as axis text and inside table cells, in the design a team used in
a given season, and color scales map team identifiers to their official
colors. Playing surfaces from 'sportyR' can be painted in a team's colors.
Team identifiers from many data providers, including the codes of
relocated franchises, are resolved to one canonical team id per league
through the team index and logo manifest of the 'SportsDataverse' logo
archive <https://github.com/sportsdataverse/sdv-assets>, which the package
reads at run time and bundles a copy of. The package is built on 'ggpath',
follows the conventions of 'nflplotR' and works with the companion
'SportsDataverse' data packages. It also includes the 'gtUtils' table
themes, color legends, cut lines, significance notation, outlier flags and
cropping and saving helpers for 'gt' tables.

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
