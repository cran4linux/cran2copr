%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  sltree
%global packver   0.1.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.1
Release:          1%{?dist}%{?buildtag}
Summary:          Structure Learning for Semiparametric/Latent Tree Models

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.6.0
Requires:         R-core >= 3.6.0
BuildRequires:    R-CRAN-igraph >= 1.2.5
BuildRequires:    R-utils 
BuildRequires:    R-stats 
BuildRequires:    R-methods 
BuildRequires:    R-grDevices 
BuildRequires:    R-graphics 
BuildRequires:    R-CRAN-mvtnorm 
BuildRequires:    R-CRAN-pcaPP 
BuildRequires:    R-CRAN-Rcpp 
Requires:         R-CRAN-igraph >= 1.2.5
Requires:         R-utils 
Requires:         R-stats 
Requires:         R-methods 
Requires:         R-grDevices 
Requires:         R-graphics 
Requires:         R-CRAN-mvtnorm 
Requires:         R-CRAN-pcaPP 
Requires:         R-CRAN-Rcpp 

%description
Learns the structure of Gaussian latent tree models (LTMs), discrete LTMs,
parametric mixed LTMs, and semiparametric tree models using information
distances and a bottom-up tree reconstruction algorithm. Gaussian models
and parametric mixed models with binary and conditionally Gaussian
variables use Pearson-correlation-based distances. Discrete models use
determinant-based distances and require the same number of observed states
across variables. Semiparametric models accommodate continuous, binary,
and ordinal variables, with latent correlations estimated under a Gaussian
copula model using Kendall's tau and bridge functions. Utilities are
provided for data simulation, tree visualization and export, and topology
comparison using the Robinson-Foulds distance. The semiparametric
framework allowing observed internal nodes is described in Zhou et al.
(2026) <doi:10.1016/j.artint.2026.104499>. Earlier structure-learning
methods assuming that all observed variables are leaf nodes are described
for discrete models in Wang et al. (2017)
<doi:10.4310/SII.2017.v10.n4.a11> and for parametric mixed models in Zhou
et al. (2020) <https://jmlr.org/papers/v21/20-365.html>.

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
