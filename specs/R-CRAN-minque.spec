%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  minque
%global packver   3.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          3.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          Various Linear Mixed Model Analyses

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildArch:        noarch
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-stats 
Requires:         R-utils 

%description
Fits linear mixed models written as a formula with the fixed and random
parts separated by '|', including crossed, nested and interaction terms,
for balanced or unbalanced data. Variance components are estimated by
minimum norm quadratic unbiased estimation, MINQUE(1) (Rao, 1971
<doi:10.1016/0047-259X(71)90001-7>), or by restricted maximum likelihood
(REML) computed as iterated MINQUE. Fixed effects are estimated by
generalized least squares, and random effects are predicted by adjusted
unbiased prediction (AUP) or best linear unbiased prediction (BLUP). For
several traits, covariance components and correlations are estimated for
every source of variation. A conditional analysis based on these
variance-covariance components (Zhu, 1995
<doi:10.1093/genetics/141.4.1633>) removes the contribution of one or more
conditioning traits from a target trait, source by source, and shows how
much of each variance component and effect they account for. Standard
errors, P-values and intervals are obtained by grouped jackknife, residual
bootstrap or residual permutation, and by a parametric bootstrap in the
conditional analysis. Computations use the mixed-model equations, so no
matrix as large as the number of observations is formed and large data
sets can be analyzed.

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
