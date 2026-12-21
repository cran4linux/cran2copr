%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  jouriepi
%global packver   1.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          Clinical Epidemiology and Biostatistics Analysis Engine

License:          AGPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-stats 
Requires:         R-stats 

%description
Provides deterministic, offline-first methods for clinical epidemiology
and biostatistics. Includes 2x2 contingency-table estimates (risk ratios,
odds ratios and risk differences), exact and asymptotic tests, and an
explicitly labelled Haldane-Anscombe correction for odds-ratio sensitivity
analysis by Haldane (1956) <doi:10.1111/j.1469-1809.1955.tb01285.x>.
Additional methods cover Mantel-Haenszel stratification, diagnostic
accuracy, DeLong receiver-operating-characteristic comparisons, additive
interaction, VanderWeele-Ding E-values by VanderWeele and Ding (2017)
<doi:10.7326/M16-2607>, decision-curve analysis by Vickers and Elkin
(2006) <doi:10.1177/0272989X06295361>, paired McNemar analysis, Fagan
post-test probabilities, line-list quality review, epidemic curves and
Cori-style reproduction-number estimation by Cori et al. (2013)
<doi:10.1093/aje/kwt133>. Functions return structured S3 results and
perform no graphical, browser or network operations.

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
