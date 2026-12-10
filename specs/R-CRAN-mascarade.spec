%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  mascarade
%global packver   0.4.4
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.4.4
Release:          1%{?dist}%{?buildtag}
Summary:          Generating Cluster Masks for Single-Cell Dimensional Reduction Plots

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5
Requires:         R-core >= 3.5
BuildRequires:    R-CRAN-ggplot2 >= 4.0.0
BuildRequires:    R-CRAN-spatstat.geom >= 3.7.3
BuildRequires:    R-CRAN-systemfonts >= 1.3.0
BuildRequires:    R-CRAN-data.table 
BuildRequires:    R-CRAN-spatstat.explore 
BuildRequires:    R-CRAN-lifecycle 
BuildRequires:    R-CRAN-polyclip 
BuildRequires:    R-CRAN-polylabelr 
BuildRequires:    R-CRAN-ggforce 
BuildRequires:    R-CRAN-vctrs 
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-CRAN-cli 
BuildRequires:    R-CRAN-Rcpp 
BuildRequires:    R-CRAN-BH 
Requires:         R-CRAN-ggplot2 >= 4.0.0
Requires:         R-CRAN-spatstat.geom >= 3.7.3
Requires:         R-CRAN-systemfonts >= 1.3.0
Requires:         R-CRAN-data.table 
Requires:         R-CRAN-spatstat.explore 
Requires:         R-CRAN-lifecycle 
Requires:         R-CRAN-polyclip 
Requires:         R-CRAN-polylabelr 
Requires:         R-CRAN-ggforce 
Requires:         R-CRAN-vctrs 
Requires:         R-CRAN-rlang 
Requires:         R-CRAN-cli 
Requires:         R-CRAN-Rcpp 

%description
Implements a procedure to automatically generate 2D masks for clusters on
dimensional reduction plots from methods like t-SNE (t-distributed
stochastic neighbor embedding) or UMAP (uniform manifold approximation and
projection), with a focus on single-cell RNA-sequencing data.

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
