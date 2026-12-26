%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  spatialcluster
%global packver   0.3.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.3.0
Release:          1%{?dist}%{?buildtag}
Summary:          Spatially Contiguous Clustering with the 'Redcap' Algorithm

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildRequires:    R-CRAN-Rcpp >= 0.12.6
BuildRequires:    R-CRAN-alphahull 
BuildRequires:    R-CRAN-deldir 
BuildRequires:    R-CRAN-dplyr 
BuildRequires:    R-CRAN-ggplot2 
BuildRequires:    R-CRAN-ggthemes 
BuildRequires:    R-methods 
BuildRequires:    R-CRAN-tibble 
BuildRequires:    R-CRAN-RcppArmadillo 
Requires:         R-CRAN-Rcpp >= 0.12.6
Requires:         R-CRAN-alphahull 
Requires:         R-CRAN-deldir 
Requires:         R-CRAN-dplyr 
Requires:         R-CRAN-ggplot2 
Requires:         R-CRAN-ggthemes 
Requires:         R-methods 
Requires:         R-CRAN-tibble 

%description
Groups spatial data into clusters of similar observations, while requiring
that each cluster forms a single spatially contiguous region. Contiguity
is enforced by first building a spanning tree from the spatial
relationships between points, and then cutting that tree into clusters
according to a matrix of distances or other measures of similarity. Trees
may be built from first-order relationships only (direct neighbours),
yielding a minimum spanning tree, or from full-order relationships between
entire clusters, using single linkage (nearest members), average linkage
(mean of all pairs), or complete linkage (furthest members). The single
and average linkage methods implement the 'Redcap' algorithm (Guo,
Regionalization with dynamically constrained agglomerative clustering and
partitioning (2008) <doi:10.1080/13658810701674970>), Results can be
visualised as maps of clusters, cluster hulls, or trees.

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
