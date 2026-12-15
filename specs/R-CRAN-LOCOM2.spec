%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  LOCOM2
%global packver   1.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.1
Release:          1%{?dist}%{?buildtag}
Summary:          A Logistic Regression Model for Testing Microbial Differential Abundance

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildRequires:    R-CRAN-Rcpp >= 1.0.11
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-permute 
BuildRequires:    R-parallel 
BuildRequires:    R-CRAN-BiocParallel 
BuildRequires:    R-CRAN-matrixStats 
BuildRequires:    R-CRAN-abind 
BuildRequires:    R-CRAN-car 
BuildRequires:    R-CRAN-RcppArmadillo 
Requires:         R-CRAN-Rcpp >= 1.0.11
Requires:         R-stats 
Requires:         R-CRAN-permute 
Requires:         R-parallel 
Requires:         R-CRAN-BiocParallel 
Requires:         R-CRAN-matrixStats 
Requires:         R-CRAN-abind 
Requires:         R-CRAN-car 

%description
Testing differential abundance at individual taxa and in a whole microbial
community. The tests are based on the log-ratio of relative abundances.
The tests accommodate continuous, discrete (binary, categorical), and
multivariate traits, and allow adjustment of confounders. For more details
see He (2026) <doi:10.64898/2026.04.07.716976>. This package also includes
the 'com2seq' function that combines two sequencing datasets (e.g., from
16S marker-gene and shotgun sequencing) for integrative analysis of
differential abundance. For more details see
<doi:10.1080/01621459.2025.2516205>.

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
