%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  futurize
%global packver   1.3.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.3.0
Release:          1%{?dist}%{?buildtag}
Summary:          Parallelize Common Functions via One Magic Function

License:          Apache License (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-future >= 1.80.0
BuildRequires:    R-utils 
Requires:         R-CRAN-future >= 1.80.0
Requires:         R-utils 

%description
The futurize() function <doi:10.48550/arXiv.2601.17578> turns sequential
map-reduce functions such as base::lapply(), purrr::map(),
'foreach::foreach() %%do%% { ... }' into concurrent alternatives, providing
you with a simple, straightforward path to scalable parallel computing via
the 'future' ecosystem <doi:10.32614/RJ-2021-048>. By combining this
transpiler function with R's native pipe operator, you have a convenient
way for speeding up iterative computations with minimal refactoring, e.g.
'lapply(xs, fcn) |> futurize()', 'purrr::map(xs, fcn) |> futurize()', and
'foreach::foreach(x = xs) %%do%% { fcn(x) } |> futurize()'. Other map-reduce
packages that can be "futurized" are 'BiocParallel', 'plyr', 'crossmap',
'pbapply' packages. There is also support for a growing set of
domain-specific packages on CRAN (e.g. 'boot', 'caret', 'DiceKriging',
'ez', 'fgsea', 'fwb', 'gamlss', 'glmmTMB', 'glmnet', 'kernelshap',
'lavaan', 'lme4', 'metafor', 'mgcv', 'mlr3', 'mlr3tuning', 'modelsummary',
'parameters', 'partykit', 'pls', 'pvclust', 'riskRegression', 'rugarch',
'sandwich', 'seriation', 'shapr', 'Sim.DiffProc', 'SimDesign', 'spdep',
'stars', 'strucchange', 'SuperLearner', 'terra', 'tm', 'TSP', and 'vegan')
and on Bioconductor (e.g. 'bumphunter', 'DESeq2', 'GenomicAlignments',
'GSVA', 'Rsamtools', 'scater', 'scuttle', 'SingleCellExperiment', and
'sva').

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
