%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  phylosem
%global packver   2.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          2.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          Phylogenetic Structural Equation Model

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.0.0
Requires:         R-core >= 4.0.0
BuildRequires:    R-CRAN-TMB 
BuildRequires:    R-CRAN-ape 
BuildRequires:    R-methods 
BuildRequires:    R-CRAN-checkmate 
BuildRequires:    R-CRAN-Matrix 
BuildRequires:    R-CRAN-viridisLite 
BuildRequires:    R-graphics 
BuildRequires:    R-CRAN-RcppEigen 
Requires:         R-CRAN-TMB 
Requires:         R-CRAN-ape 
Requires:         R-methods 
Requires:         R-CRAN-checkmate 
Requires:         R-CRAN-Matrix 
Requires:         R-CRAN-viridisLite 
Requires:         R-graphics 

%description
Applies phylogenetic comparative methods (PCM) and phylogenetic trait
imputation using structural equation models (SEM), extending methods from
Thorson et al. (2023) <doi:10.1111/2041-210X.14076>. This implementation
includes a minimal set of features, to allow users to easily read all of
the documentation and source code.  PCM using SEM includes phylogenetic
linear models and structural equation models as nested submodels, but also
allows imputation of missing values.  Features and comparison with other
packages are described in Thorson and van der Bijl (2023)
<doi:10.1111/jeb.14234>.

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
