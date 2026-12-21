%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  diagnosticSummary
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Diagnostic Accuracy Summaries for Binary Classifiers

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildArch:        noarch
BuildRequires:    R-CRAN-pROC 
BuildRequires:    R-CRAN-binom 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-CRAN-pROC 
Requires:         R-CRAN-binom 
Requires:         R-stats 
Requires:         R-utils 

%description
Summarizes the diagnostic accuracy of predicted probabilities against a
binary reference standard. Reports sensitivity, specificity, predictive
values, likelihood ratios, the area under the receiver operating
characteristic (ROC) curve, and other measures with confidence intervals,
overall, across thresholds, and by subgroup. Includes tests to compare
models, such as DeLong et al. (1988) <doi:10.2307/2531595> for ROC curves,
an intention-to-diagnose analysis for tests with ungradable results
(Schuetz et al. 2012 <doi:10.1136/bmj.e6717>), and plots such as ROC,
precision-recall, calibration, and decision curves (Vickers and Elkin 2006
<doi:10.1177/0272989X06295361>).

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
