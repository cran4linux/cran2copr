%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  svylearn
%global packver   0.3.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.3.1
Release:          1%{?dist}%{?buildtag}
Summary:          Design-Consistent Statistical Learning, Calibration, and Inference for Complex Surveys

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-stats 
BuildRequires:    R-utils 
BuildRequires:    R-graphics 
BuildRequires:    R-splines 
Requires:         R-stats 
Requires:         R-utils 
Requires:         R-graphics 
Requires:         R-splines 

%description
Combines whole-cluster resampling, training-fold weighted preprocessing,
nested tuning, probability recalibration and design-based evaluation for
binary, continuous, count and multiclass outcomes in cross-sectional and
longitudinal probability samples. Survey design inference is delegated to
the 'survey' package. Optional learner adapters are loaded only when
requested. Includes weighted principal components, time-eligible
trajectory features, population utility, calibration, transport-balance,
sensitivity and conformal evaluation diagnostics. Sequential retention
models can be refitted inside nested validation to construct attrition
weights from baseline panel rosters. Implements reusable elements of the
workflow described by Adetunji et al. (2026)
<doi:10.29244/currbiomed.5.1.7>.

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
