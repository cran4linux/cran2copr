%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  OptimalBinningWoE
%global packver   1.16.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.16.1
Release:          1%{?dist}%{?buildtag}
Summary:          Optimal Binning and Weight of Evidence Framework for Modeling

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildRequires:    R-CRAN-Rcpp 
BuildRequires:    R-CRAN-recipes 
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-CRAN-tibble 
BuildRequires:    R-CRAN-dials 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
BuildRequires:    R-graphics 
Requires:         R-CRAN-Rcpp 
Requires:         R-CRAN-recipes 
Requires:         R-CRAN-rlang 
Requires:         R-CRAN-tibble 
Requires:         R-CRAN-dials 
Requires:         R-stats 
Requires:         R-utils 
Requires:         R-graphics 

%description
High-performance implementation of 29 binning algorithms (22 for numerical
and 17 for categorical features, 10 of them for both) for Weight of
Evidence ('WoE') transformation, credit scoring, and risk modeling.
Methods include exact dynamic programming over levels ordered by event
rate, Bayesian evidence maximization under order restrictions,
entropy-based ('MDLP') partitioning, chi-square ('ChiMerge') and Fisher
test merging, isotonic regression, kernel-density binning,
divergence-based merging, sketch-based binning (KLL and Count-Min), and
greedy merging heuristics. Features a default algorithm chosen from the
target type, monotonicity enforcement where the algorithm supports it, and
efficient handling of large datasets via 'Rcpp'. Provides automated
variable screening by Information Value strength and bin ordering, and
generation of the equivalent 'SQL' 'CASE' expressions for in-database
scoring. Fully integrated with the 'tidymodels' ecosystem for building
robust machine learning pipelines. Based on methods described in Siddiqi
(2006) <doi:10.1002/9781119201731> and Navas-Palencia (2020)
<doi:10.48550/arXiv.2001.08025>.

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
