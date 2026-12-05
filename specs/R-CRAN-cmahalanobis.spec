%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  cmahalanobis
%global packver   1.2.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.2.0
Release:          1%{?dist}%{?buildtag}
Summary:          Calculate Distance Measures for DataFrames

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildArch:        noarch
BuildRequires:    R-stats 
BuildRequires:    R-graphics 
BuildRequires:    R-CRAN-matrixStats 
Requires:         R-stats 
Requires:         R-graphics 
Requires:         R-CRAN-matrixStats 

%description
It provides functions that calculate Mahalanobis distance, Euclidean
distance, Manhattan distance, Chebyshev distance, Hamming distance,
Canberra distance, Minkowski dissimilarity (distance defined for p >= 1),
Cosine dissimilarity, Bhattacharyya dissimilarity, Jaccard distance,
Hellinger distance, Bray-Curtis dissimilarity, Sorensen-Dice
dissimilarity, Pearson, Kendall and Spearman dissimilarities and
correlations between each pair of species in a list of data frames. These
statistics are fundamental in various fields, such as cluster analysis,
classification, and other applications of machine learning and data
mining, where assessing similarity or dissimilarity between data is
crucial. The package is designed to be flexible and easily integrated into
data analysis workflows, providing reliable tools for evaluating distances
in multidimensional contexts.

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
