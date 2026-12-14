%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  peabiru
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Multimodal Routing on 'OpenStreetMap' and 'GTFS' Networks

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.2
Requires:         R-core >= 4.2
BuildRequires:    R-CRAN-tibble >= 3.0.0
Requires:         R-CRAN-tibble >= 3.0.0

%description
Builds multimodal transport networks from 'OpenStreetMap' extracts, 'GTFS'
feeds and, optionally, an elevation raster, and routes on them by walking,
cycling, driving and public transport. Computes travel-time matrices,
accessibility to opportunities, isochrones, detailed itineraries and trip
options that trade off travel time, fare, transfers and walking. Supports
fare structures, slope-aware walking and cycling, and scenarios of car
speeds and cycling stress applied per call without rebuilding the network.
The routing engine is written in 'Rust': it runs inside the R session with
no 'Java' runtime, keeps the network in memory, uses all cores, and is
shared with the 'Python' and 'JavaScript' packages of the same name. The
methods follow Conveyal's 'R5' routing engine, Conway, Byrd and van der
Linden (2017) <doi:10.3141/2653-06>, with the round-based public transport
routing of Delling, Pajor and Werneck (2015) <doi:10.1287/trsc.2014.0534>,
the travel-time percentiles of Conway, Byrd and van Eggermond (2018)
<doi:10.5198/jtlu.2018.1074>, the fare-constrained routing of Conway and
Stewart (2019) <doi:10.1080/13658816.2019.1605075> and the contraction
hierarchies of Geisberger, Sanders, Schultes and Vetter (2012)
<doi:10.1287/trsc.1110.0401>.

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
