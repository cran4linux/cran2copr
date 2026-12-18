%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  FLASHMM
%global packver   2.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          2.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          Fast and Scalable Linear Mixed-Effects Model Fitting and Testing

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildArch:        noarch
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-MASS 
BuildRequires:    R-CRAN-Matrix 
Requires:         R-stats 
Requires:         R-CRAN-MASS 
Requires:         R-CRAN-Matrix 

%description
Fits linear mixed-effects models (LMMs) and tests their fixed effects and
variance components in large-scale data. Parameters are estimated by
restricted maximum likelihood (REML) or maximum likelihood (ML) with a
Fisher scoring algorithm that uses only summary-level statistics, so model
fitting is fast and memory-efficient, its cost does not grow with the
number of observations, and thousands of response variables can be
analyzed at once. The parameters of variance components may take negative
values, so a zero variance lies in the interior of the parameter space and
the likelihood ratio, Wald and score tests follow the usual chi-square
distributions. The methods are powerful for differential expression
analysis of multi-sample, multi-cell-type single-cell RNA sequencing
(scRNA-seq) data, and are also well suited to genome-wide association
studies (GWAS), in which the null model is fitted once and each genetic
variant is tested by a fast score test.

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
