%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  Newdistns
%global packver   2.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          2.1
Release:          1%{?dist}%{?buildtag}
Summary:          Computes Pdf, Cdf, Quantile and Random Numbers, Measures of Inference for 19 General Families of Distributions

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildArch:        noarch
BuildRequires:    R-CRAN-AdequacyModel 
Requires:         R-CRAN-AdequacyModel 

%description
Computes the probability density function, cumulative distribution
function, quantile function, random numbers and measures of inference for
the following general families of distributions (each family defined in
terms of an arbitrary cdf G): Marshall Olkin G distributions,
exponentiated G distributions, beta G distributions, gamma G
distributions, Kumaraswamy G distributions, generalized beta G
distributions, beta extended G distributions, gamma G distributions, gamma
uniform G distributions, beta exponential G distributions, Weibull G
distributions, log gamma G I distributions, log gamma G II distributions,
exponentiated generalized G distributions, exponentiated Kumaraswamy G
distributions, geometric exponential Poisson G distributions,
truncated-exponential skew-symmetric G distributions, modified beta G
distributions, and exponentiated exponential Poisson G distributions.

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
