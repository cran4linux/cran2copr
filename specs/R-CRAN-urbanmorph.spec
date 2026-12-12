%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  urbanmorph
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Urban Morphometrics and Urban-Fabric Typology

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-stats 
Requires:         R-utils 

%description
Quantitative description of urban form from building footprints and their
plots or tessellation cells, following the 'momepy' characters of
Fleischmann (2019) <doi:10.21105/joss.01807> and the typology method of
Fleischmann et al. (2022) <doi:10.1177/23998083211059835>. Computes
dimension, shape, intensity and distribution characters of buildings,
cells and blocks, contiguity and distance-based spatial weights,
contextual statistics over k-order neighbourhoods (mean, median,
interquartile and interdecile range, Simpson diversity, Theil and Gini),
standardisation, principal components, k-means++ and Ward clustering, the
choice of the number of types by the elbow of the within-cluster sum of
squares (Satopaa et al. 2011 <doi:10.1109/ICDCSW.2011.20>), silhouette,
Calinski-Harabasz and Davies-Bouldin indices, and rule-based type cards.
Written in base R; polygons are plain coordinate matrices with the nesting
of 'sf', so 'sf' objects can be passed directly. It is the analytical core
of the 'QGIS' plugin '02Morphometrics'.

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
