%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  TeachFreeSortR
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Teaching Tools for Free-Sorting Data Analysis

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-dplyr 
BuildRequires:    R-CRAN-ggplot2 
BuildRequires:    R-CRAN-ggrepel 
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-CRAN-smacof 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-vegan 
Requires:         R-CRAN-dplyr 
Requires:         R-CRAN-ggplot2 
Requires:         R-CRAN-ggrepel 
Requires:         R-CRAN-rlang 
Requires:         R-CRAN-smacof 
Requires:         R-stats 
Requires:         R-CRAN-vegan 

%description
A companion package for a French-language university course on the free
sorting task ('tri libre'), a method widely used in sensory analysis and
perceptual mapping; the full course material is available at
<https://galharret.github.io/TL/>. Provides a pedagogical, step-by-step
reimplementation of the classical free-sorting workflow: computing
individual and total dissimilarity matrices between stimuli from sorting
partitions, deriving the consensus partition by maximizing the mean
Adjusted Rand Index as in Courcoux, Faye and Qannari (2014)
<doi:10.1016/j.foodqual.2013.06.013>, performing multidimensional scaling
with 'smacof', assessing configuration stability with Procrustes-aligned
bootstrap confidence ellipses, and visualizing the resulting maps with
'ggplot2'. Designed for teaching purposes, to let students inspect and
compare each step of the analysis rather than relying on a single opaque
function.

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
