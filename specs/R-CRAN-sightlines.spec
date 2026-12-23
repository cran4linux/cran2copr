%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  sightlines
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Visibility Analysis on Terrain Rasters

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildRequires:    R-CRAN-ggplot2 >= 3.4.0
BuildRequires:    R-CRAN-terra >= 1.7.0
BuildRequires:    R-CRAN-igraph >= 1.4.0
BuildRequires:    R-CRAN-sf >= 1.0.9
BuildRequires:    R-CRAN-Rcpp >= 1.0.7
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-stats 
BuildRequires:    R-grDevices 
BuildRequires:    R-utils 
Requires:         R-CRAN-ggplot2 >= 3.4.0
Requires:         R-CRAN-terra >= 1.7.0
Requires:         R-CRAN-igraph >= 1.4.0
Requires:         R-CRAN-sf >= 1.0.9
Requires:         R-CRAN-Rcpp >= 1.0.7
Requires:         R-CRAN-rlang 
Requires:         R-stats 
Requires:         R-grDevices 
Requires:         R-utils 

%description
Computes viewsheds (the areas visible from given points) from Digital
Terrain Models (DTMs) with a native line-of-sight engine, offering the
exact and the fast algorithms that Franklin and Ray (1994)
<https://wrfranklin.org/p/84-edinburgh-sdh94-higher-not-better.pdf> call
R3 and R2, with correction for Earth curvature and atmospheric refraction.
It provides visibility analyses used in landscape archaeology and
landscape studies: continuous outputs (angle relative to the local
horizon, and offset needed to be visible); cumulative viewsheds with Monte
Carlo significance testing after Wheatley (1995)
<doi:10.1201/9780367810467-13>; fuzzy viewsheds expressing the decay of
visual clarity with distance after Fisher (1994, ISBN:9780748401413) and
Ogburn (2006) <doi:10.1016/j.jas.2005.08.005>; probable viewsheds
expressing uncertainty due to DTM error after Fisher (1995)
<doi:10.1068/b220527>; visibility from and of routes; and directed
intervisibility networks. The package follows a compute-once design: a
visibility surface is built once and reused by every analysis function,
and plotting is decoupled from computation through 'ggplot2' methods.
Results of the 'movecost' package (least-cost paths, networks, cost
boundaries) can be used directly as inputs.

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
