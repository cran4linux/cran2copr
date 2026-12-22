%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  ecatools
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Simulation and Analysis of Elementary Cellular Automata

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.6.0
Requires:         R-core >= 3.6.0
BuildRequires:    R-CRAN-Rcpp >= 1.0.0
BuildRequires:    R-graphics 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-CRAN-Rcpp >= 1.0.0
Requires:         R-graphics 
Requires:         R-stats 
Requires:         R-utils 

%description
Fast simulation and analysis of the 256 elementary cellular automata in
the numbering of Wolfram (1983) <doi:10.1103/RevModPhys.55.601>. Besides
space-time diagrams, the package provides rule symmetries and equivalence
classes, structural properties (permutivity, linearity, number
conservation, totalism), exhaustive analysis of the global dynamics on
finite rings (attractors, basins, transients, Garden-of-Eden states,
maximum periods), de Bruijn and pair graphs (preimage counting,
surjectivity and injectivity tests, orphans), statistical measures (block
entropies, damage spreading, Lyapunov exponents, Derrida plots, mean-field
and local structure approximations) and pattern analysis (regular-domain
filters and travelling structures).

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
