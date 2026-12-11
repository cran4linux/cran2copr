%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  bnlearn
%global packver   5.3
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          5.3
Release:          1%{?dist}%{?buildtag}
Summary:          Bayesian Network Structure Learning, Parameter Learning and Inference

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.4.0
Requires:         R-core >= 4.4.0
BuildRequires:    R-methods 
BuildRequires:    R-parallel 
Requires:         R-methods 
Requires:         R-parallel 

%description
Bayesian network structure learning, parameter learning and inference.
This package implements constraint-based (PC, GS, IAMB, Inter-IAMB,
IAMB-FDR, MMPC, Hiton-PC, HPC), pairwise (ARACNE and Chow-Liu),
score-based (Hill-Climbing and Tabu Search) and hybrid (MMHC, RSMAX2,
H2PC) structure learning algorithms for discrete, Gaussian, conditional
Gaussian and zero-inflated count networks, along with many score functions
and conditional independence tests. Causal discovery (DirectLiNGAM),
structure learning from incomplete data (Structural EM) and the Naive
Bayes and Tree-Augmented Naive Bayes (TAN) classifiers are also
implemented. Parameter estimation (maximum likelihood, Bayesian and EM for
incomplete data) and inference (conditional probability queries,
prediction, imputation, interventions and counterfactuals) are supported,
as well as cross-validation, bootstrap and model averaging. Some utility
functions (data preprocessing, model comparison and manipulation, random
data generation, simple and advanced plots) are included. Development
snapshots with the latest bugfixes are available from
<https://www.bnlearn.com/>.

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
