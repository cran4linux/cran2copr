%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  pegs
%global packver   0.4
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.4
Release:          1%{?dist}%{?buildtag}
Summary:          Pseudo-Expectation Gauss-Seidel

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 2.15
Requires:         R-core >= 2.15
BuildRequires:    R-stats 
Requires:         R-stats 

%description
A lightweight, dependency-free, and simplified implementation of the
Pseudo-Expectation Gauss-Seidel (PEGS) algorithm. It fits the multivariate
ridge regression model for genomic prediction Xavier and Habier (2022)
<doi:10.1186/s12711-022-00730-w> and Xavier et al. (2025)
<doi:10.1093/genetics/iyae179>, providing heritability estimates, genetic
correlations, breeding values, and regression coefficient estimates for
prediction. It also implements mega structural equation modeling (Xavier
et al., 2025), which models many response variables through latent spaces
of univariate genomic estimated breeding values. This package provides an
alternative to the 'bWGR' package by Xavier et al. (2019)
<doi:10.1093/bioinformatics/btz794> by using 'LAPACK' for its algebraic
operations.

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
