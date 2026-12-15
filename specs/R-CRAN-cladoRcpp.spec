%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  cladoRcpp
%global packver   0.15.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.15.1
Release:          1%{?dist}%{?buildtag}
Summary:          C++ Implementations of Phylogenetic Cladogenesis Calculations

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildRequires:    R-CRAN-Rcpp 
BuildRequires:    R-CRAN-RcppArmadillo 
Requires:         R-CRAN-Rcpp 

%description
Various cladogenesis-related calculations that are slow in pure R are
implemented in C++ with Rcpp. These include the calculation of the
probability of various scenarios for the inheritance of geographic range
at the divergence events on a phylogenetic tree, and other calculations
necessary for models which are not continuous-time markov chains (CTMC),
but where change instead occurs instantaneously at speciation events.
Typically these models must assess the probability of every possible
combination of (ancestor state, left descendent state, right descendent
state).  This means that there are up to (# of states)^3 combinations to
investigate, and in biogeographical models, there can easily be hundreds
of states, so calculation time becomes an issue.  C++ implementation plus
clever tricks (many combinations can be eliminated a priori) can greatly
speed the computation time over naive R implementations.  CITATION INFO:
This package is the result of my Ph.D. research, please cite the package
if you use it!  Type: citation(package="cladoRcpp") to get the citation
information.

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
