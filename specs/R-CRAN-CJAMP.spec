%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  CJAMP
%global packver   0.1.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.1
Release:          1%{?dist}%{?buildtag}
Summary:          Copula-Based Joint Analysis of Multiple Phenotypes

License:          GPL-2
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildArch:        noarch
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-optimx 
Requires:         R-stats 
Requires:         R-CRAN-optimx 

%description
We provide a computationally efficient and robust implementation of the
recently proposed C-JAMP (Copula-based Joint Analysis of Multiple
Phenotypes) method (Konigorski et al., 2019, submitted). C-JAMP allows
estimating and testing the association of one or multiple predictors on
multiple outcomes in a joint model, and is implemented here with a focus
on large-scale genome-wide association studies with two phenotypes. The
use of copula functions allows modeling a wide range of multivariate
dependencies between the phenotypes, and previous results are supporting
that C-JAMP can increase the power of association studies to identify
associated genetic variants in comparison to existing methods (Konigorski,
Yilmaz, Pischon, 2016, <DOI:10.1186/s12919-016-0045-6>; Konigorski,
Yilmaz, Bull, 2014, <DOI:10.1186/1753-6561-8-S1-S72>). In addition to the
C-JAMP functions, functions are available to generate genetic and
phenotypic data, to compute the minor allele frequency (MAF) of genetic
markers, and to estimate the phenotypic variance explained by genetic
markers.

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
