%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  lex1dx
%global packver   0.1.3
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.3
Release:          1%{?dist}%{?buildtag}
Summary:          Fast 1-D k-Means with a 0.01% Relative Excess SSE Tolerance

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildRequires:    R-CRAN-Rcpp 
Requires:         R-CRAN-Rcpp 

%description
Fast one-dimensional k-means clustering, for scalar quantization, binning
and histogram design. Partitions one-dimensional numeric data into k
contiguous clusters with a low within-cluster sum of squares. The default
tuned pipeline sorts the data, collapses to M = max(4096, 32k) groups,
runs a weighted wilber-interp dynamic program, and refines the cuts.
Optional grouping to 0 through 9 significant digits (mode 'sig5' is an
alias for sig 5) is provided, with a k-preserving fallback when grouping
would leave fewer than k groups. An exact path, a choice of Fisher or
wilber-interp solver, and optional observation weights are also provided.
The C++17 core is shared with the 'Python' package. A 'Scala' port of the
same algorithm, with no C++ dependency, is in the same repository. Method
details are given in Sriram (2026) <doi:10.5281/zenodo.24543220>.
Objectives and defaults differ from 'lex1d', which remains the
paper-faithful exact-quality reference.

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
