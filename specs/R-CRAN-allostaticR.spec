%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  allostaticR
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Allostatic Load Estimation and Analysis

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-ggplot2 >= 3.4.0
BuildRequires:    R-splines 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-CRAN-ggplot2 >= 3.4.0
Requires:         R-splines 
Requires:         R-stats 
Requires:         R-utils 

%description
Estimation and analysis of allostatic load from biomarker panels.
Protocols define biomarkers, physiological systems, risk directions and
missing-data rules; references are fitted as pooled, stratified or
age-conditional thresholds, or as means and standard deviations, and
applied unchanged to new cohorts and visits. Scores include counts,
proportions, z-scores and system-balanced indices. Analyses cover group
decomposition, risk patterns, measurement and biological variation,
calibration bootstrap, specification analysis, cross-validated comparison
with outcomes, survey weights, multiple imputation, cohort harmonization,
outlier detection and longitudinal models. Methods follow Seeman et al.
(1997) <doi:10.1001/archinte.1997.00440400111013>.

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
