%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  LDM
%global packver   6.0.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          6.0.1
Release:          1%{?dist}%{?buildtag}
Summary:          Testing Hypotheses About the Microbiome using the Linear Decomposition Model

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildArch:        noarch
BuildRequires:    R-CRAN-GUniFrac 
BuildRequires:    R-CRAN-vegan 
BuildRequires:    R-CRAN-permute 
BuildRequires:    R-parallel 
BuildRequires:    R-CRAN-BiocParallel 
BuildRequires:    R-CRAN-matrixStats 
BuildRequires:    R-CRAN-castor 
BuildRequires:    R-CRAN-phangorn 
BuildRequires:    R-CRAN-modeest 
Requires:         R-CRAN-GUniFrac 
Requires:         R-CRAN-vegan 
Requires:         R-CRAN-permute 
Requires:         R-parallel 
Requires:         R-CRAN-BiocParallel 
Requires:         R-CRAN-matrixStats 
Requires:         R-CRAN-castor 
Requires:         R-CRAN-phangorn 
Requires:         R-CRAN-modeest 

%description
A single analysis path that includes distance-based ordination, global
tests of any effect of the microbiome, and tests of the effects of
individual taxa with false-discovery-rate (FDR) control. It accommodates
both continuous and discrete covariates as well as interaction terms to be
tested either singly or in combination, allows for adjustment of
confounding covariates, and uses permutation-based p-values that can
control for sample correlations. It can be applied to transformed data,
and an omnibus test can combine results from analyses conducted on
different transformation scales. It can also be used for testing
presence-absence associations based on infinite number of rarefaction
replicates, testing mediation effects of the microbiome, analyzing
censored time-to-event outcomes, and for compositional analysis by fitting
linear models to centered-log-ratio taxa count data.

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
