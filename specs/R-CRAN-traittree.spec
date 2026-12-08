%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  traittree
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Scale Phylogenies by Phenotypic Change

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildArch:        noarch
BuildRequires:    R-CRAN-raster 
BuildRequires:    R-CRAN-ape 
BuildRequires:    R-CRAN-Rphylopars 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-phytools 
Requires:         R-CRAN-raster 
Requires:         R-CRAN-ape 
Requires:         R-CRAN-Rphylopars 
Requires:         R-stats 
Requires:         R-CRAN-phytools 

%description
Rescales the branches of a phylogeny from units of time to units of
phenotypic change, using ancestral trait reconstruction. Uncertainty in
the reconstruction can be carried through to downstream analyses by
drawing trees from the joint posterior of the ancestral states. Also
blends phylogenetic and trait distances following Cadotte, Albert and
Walker (2013) <doi:10.1111/ele.12161>, and maps phylogenetic diversity and
its standardized index, with exact null moments from Nipperess and Matsen
(2013) <doi:10.1111/2041-210X.12042> and the rarefaction of Sandel (2018)
<doi:10.1111/ecog.02967>.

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
