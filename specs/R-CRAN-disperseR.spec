%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  disperseR
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Classification of Animal Movements

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5
Requires:         R-core >= 3.5
BuildArch:        noarch
BuildRequires:    R-CRAN-ggplot2 >= 3.5.0
BuildRequires:    R-CRAN-dplyr >= 1.1.0
BuildRequires:    R-CRAN-tidyr 
BuildRequires:    R-CRAN-sf 
BuildRequires:    R-CRAN-ctmm 
BuildRequires:    R-CRAN-momentuHMM 
BuildRequires:    R-CRAN-dbscan 
BuildRequires:    R-CRAN-purrr 
BuildRequires:    R-CRAN-igraph 
BuildRequires:    R-CRAN-tibble 
BuildRequires:    R-CRAN-rlang 
Requires:         R-CRAN-ggplot2 >= 3.5.0
Requires:         R-CRAN-dplyr >= 1.1.0
Requires:         R-CRAN-tidyr 
Requires:         R-CRAN-sf 
Requires:         R-CRAN-ctmm 
Requires:         R-CRAN-momentuHMM 
Requires:         R-CRAN-dbscan 
Requires:         R-CRAN-purrr 
Requires:         R-CRAN-igraph 
Requires:         R-CRAN-tibble 
Requires:         R-CRAN-rlang 

%description
Tools to segment and classify animal movement trajectories, with a focus
on long-range movements. Tracks can be regularised with continuous-time
movement models from 'ctmm' and classified into behavioural states with
hidden Markov models from 'momentuHMM'. Area-restricted phases (ARP) are
then identified with density-based spatial clustering ('dbscan'), linked
through time, and the movements between them are classified according to
the spatial network of previously visited areas (unanchored movement,
loops, network expansion and internal transit).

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
