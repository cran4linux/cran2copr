%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  DisentFunSpaces
%global packver   0.8.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.8.1
Release:          1%{?dist}%{?buildtag}
Summary:          Build and Compare Functional Spaces from Mixed-Type Trait Data

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1
Requires:         R-core >= 4.1
BuildArch:        noarch
BuildRequires:    R-CRAN-bslib >= 0.9.0
BuildRequires:    R-CRAN-ade4 
BuildRequires:    R-CRAN-ape 
BuildRequires:    R-CRAN-vegan 
BuildRequires:    R-CRAN-FNN 
BuildRequires:    R-CRAN-geometry 
BuildRequires:    R-CRAN-MASS 
BuildRequires:    R-grDevices 
BuildRequires:    R-CRAN-ggplot2 
BuildRequires:    R-CRAN-shiny 
BuildRequires:    R-CRAN-DT 
BuildRequires:    R-CRAN-htmltools 
BuildRequires:    R-parallel 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-zip 
Requires:         R-CRAN-bslib >= 0.9.0
Requires:         R-CRAN-ade4 
Requires:         R-CRAN-ape 
Requires:         R-CRAN-vegan 
Requires:         R-CRAN-FNN 
Requires:         R-CRAN-geometry 
Requires:         R-CRAN-MASS 
Requires:         R-grDevices 
Requires:         R-CRAN-ggplot2 
Requires:         R-CRAN-shiny 
Requires:         R-CRAN-DT 
Requires:         R-CRAN-htmltools 
Requires:         R-parallel 
Requires:         R-stats 
Requires:         R-utils 
Requires:         R-CRAN-zip 

%description
Generalises the framework of Toussaint et al. (2026)
<doi:10.1002/ecog.08578> to any trait dataset. Traits are described by a
type (continuous, ordinal, nominal, binary, multichoice, fuzzy-coded,
circular) and assigned to functional dimensions (e.g. locomotion, diet,
reproduction). A functional space is built for each dimension and for any
combination of dimensions from a generalised Gower distance (Pavoine et
al. (2009) <doi:10.1111/j.1600-0706.2008.16668.x>) followed by a Principal
Coordinates Analysis. Spaces are compared with Procrustes tests, and
species-level functional uniqueness (FUn), specialisation (FSp) and FUSE
are computed in each space. Groups of species defined by any categorical
attribute that is not a trait (origin, human uses, migration, threat
status...) are compared in each space (convex hull overlap and functional
beta diversity, Villeger et al. (2013) <doi:10.1111/geb.12021>;
PERMANOVA), and the species of focal groups are positioned relative to a
reference group (e.g. non-native relative to native species: functional
novelty, loss of uniqueness, change in functional richness with null
models). A 'shiny' application exposes the full workflow, and the whole
analysis can be exported as a reproducible project (data, numbered
scripts, parameters, results and a Methods and Results report). Example
data: observed traits of 2000 bird species, described by the traits of
Toussaint et al. (2026), from AVONET (Tobias et al. (2022)
<doi:10.1111/ele.13898>), EltonTraits (Wilman et al. (2014)
<doi:10.1890/13-1917.1>) and the Amniote life-history database (Myhrvold
et al. (2015) <doi:10.1890/15-0846R.1>).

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
