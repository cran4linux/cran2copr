%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  openCHAID
%global packver   0.2.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.0
Release:          1%{?dist}%{?buildtag}
Summary:          CHAID and Exhaustive CHAID Trees Validated Against 'IBM SPSS Statistics'

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-parallel 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-parallel 
Requires:         R-stats 
Requires:         R-utils 

%description
Grows CHAID (Kass, 1980) <doi:10.2307/2986296> and Exhaustive CHAID
(Biggs, de Ville and Suen, 1991) <doi:10.1080/02664769100000005> trees for
nominal, ordinal and continuous responses, with nominal (free), ordinal
(monotonic) and floating predictors, Bonferroni-adjusted p-values, minimum
node size rules, frequency and influence weights, missing values as
categories, binning of numeric predictors, misclassification costs, gains
and risk tables. Merging, splitting and stopping rules follow the 'IBM
SPSS Statistics' TREE procedure, so that the default settings give the
SPSS tree; they were compared with SPSS 27 and SPSS 32 on pre-registered
sets of trees. Beyond SPSS: exact and permutation p-values, a permutation
adjustment for the search over mergings, cross-validated pruning, honest
estimation, confidence intervals of node probabilities, bootstrap
stability and variable importance, optional multi-core work, plotting
through 'partykit', and an engine for 'parsnip' and learners for 'mlr3'.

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
