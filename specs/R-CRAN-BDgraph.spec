%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  BDgraph
%global packver   2.76
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          2.76
Release:          1%{?dist}%{?buildtag}
Summary:          Bayesian Structure Learning in Undirected Graphical Models

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.6.0
Requires:         R-core >= 3.6.0
BuildRequires:    R-CRAN-igraph 
BuildRequires:    R-CRAN-ggplot2 
BuildRequires:    R-grid 
BuildRequires:    R-CRAN-pROC 
Requires:         R-CRAN-igraph 
Requires:         R-CRAN-ggplot2 
Requires:         R-grid 
Requires:         R-CRAN-pROC 

%description
Estimates the structure of undirected graphical models for continuous,
ordinal, discrete, count, and mixed data. Implements birth-death and
reversible-jump Markov chain Monte Carlo and marginal pseudo-likelihood
methods. Provides tools for graph selection and simulation, as well as
conditional prediction from Gaussian, Student-t, Gaussian copula, and
discrete Weibull fits. Methods are described by Mohammadi and Wit (2015)
<doi:10.1214/14-BA889>, Mohammadi et al. (2023)
<doi:10.1080/01621459.2021.1996377>, Dobra and Mohammadi (2018)
<doi:10.1214/18-AOAS1164>, and Mohammadi et al. (2025)
<doi:10.1214/25-BA1561>.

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
