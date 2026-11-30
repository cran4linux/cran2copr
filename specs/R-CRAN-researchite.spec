%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  researchite
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Sample Size Planning with Methods Text and References

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildArch:        noarch
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-stats 
Requires:         R-utils 

%description
Sample size calculations for the study designs most used in health and
social research: estimating a proportion or mean (with finite-population
correction and design effect), comparing two groups (proportions, means,
paired data), case-control and cohort studies, diagnostic accuracy,
Buderer (1996) <doi:10.1111/j.1553-2712.1996.tb03538.x>, correlation and
regression, one-way and repeated-measures analysis of variance, logistic
regression, Hsieh, Bloch and Larsen (1998)
<doi:10.1002/(SICI)1097-0258(19980730)17:14%%3C1623::AID-SIM871%%3E3.0.CO;2-S>,
survival, Schoenfeld (1983) <doi:10.2307/2531021>, incidence rates,
non-inferiority and equivalence trials, longitudinal designs, Diggle,
Heagerty, Liang and Zeger (2002, ISBN:9780198524847), and
cluster-randomised trials with unequal cluster sizes, Eldridge, Ashby and
Kerry (2006) <doi:10.1093/ije/dyl129>, with adjustment for several primary
outcomes and for nonresponse. Each result can be turned into a
ready-to-use methods paragraph that states every assumption, the target
before and after nonresponse and the adjustments made, with the formula
and references. The same calculations power the sample size calculator at
<https://researchite.com/sample-size>.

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
