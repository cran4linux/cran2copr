%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  UniversalShrink
%global packver   0.1.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.1
Release:          1%{?dist}%{?buildtag}
Summary:          Regularized Pseudo-Inverse Estimation of High-Dimensional Covariance Matrices and Functions Thereof by Shrinkage

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildRequires:    R-CRAN-MASS 
BuildRequires:    R-CRAN-Rcpp 
BuildRequires:    R-CRAN-pbapply 
Requires:         R-CRAN-MASS 
Requires:         R-CRAN-Rcpp 
Requires:         R-CRAN-pbapply 

%description
Develops methods for regularized linear and nonlinear shrinkage estimation
of high-dimensional quantities such as the covariance matrix, precision
matrix and optimal portfolio weights, building on recent theoretical
results by Bodnar and Parolya (2025, 2026) <doi:10.1090/tpms/1239>,
<doi:10.1214/25-AOS2602>. These approaches stabilize sample-based
estimators by shrinking noisy eigenvalues of the sample covariance matrix
and its (pseudo-)inverses, including the standard inverse, Moore-Penrose
inverse, ridge inverse and Moore-Penrose-ridge (MPR) inverse, toward
smoother targets. This improves numerical conditioning and enhances
out-of-sample performance.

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
