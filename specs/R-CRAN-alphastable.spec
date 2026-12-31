%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  alphastable
%global packver   0.2.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.1
Release:          1%{?dist}%{?buildtag}
Summary:          Inference for Stable Distribution

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.4.0
Requires:         R-core >= 3.4.0
BuildArch:        noarch
BuildRequires:    R-CRAN-mvtnorm 
BuildRequires:    R-CRAN-nnls 
BuildRequires:    R-CRAN-stabledist 
BuildRequires:    R-CRAN-nlme 
Requires:         R-CRAN-mvtnorm 
Requires:         R-CRAN-nnls 
Requires:         R-CRAN-stabledist 
Requires:         R-CRAN-nlme 

%description
Developed to perform the tasks given by the following. 1-computing the
probability density function and distribution function of a univariate
stable distribution; 2- generating from univariate stable, truncated
stable, multivariate elliptically contoured stable, and bivariate strictly
stable distributions; 3- estimating the parameters of univariate symmetric
stable, skew stable, Cauchy, multivariate elliptically contoured stable,
and multivariate strictly stable distributions; 4- estimating the
parameters of the mixture of symmetric stable and mixture of Cauchy
distributions.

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
