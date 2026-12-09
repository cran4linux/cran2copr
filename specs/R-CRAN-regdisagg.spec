%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  regdisagg
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Coherent Spatio-Temporal Disaggregation of Regional Accounts

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.0.0
Requires:         R-core >= 4.0.0
BuildRequires:    R-CRAN-TMB >= 1.9.0
BuildRequires:    R-CRAN-Matrix 
BuildRequires:    R-methods 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
BuildRequires:    R-graphics 
BuildRequires:    R-grDevices 
BuildRequires:    R-CRAN-RcppEigen 
Requires:         R-CRAN-TMB >= 1.9.0
Requires:         R-CRAN-Matrix 
Requires:         R-methods 
Requires:         R-stats 
Requires:         R-utils 
Requires:         R-graphics 
Requires:         R-grDevices 

%description
Estimates high-frequency (e.g., quarterly) values of regional aggregates
such as gross regional domestic product from low-frequency (e.g., annual)
regional totals and high-frequency totals of the parent regions.
Within-period shares follow a log-linear model with an optional indicator,
parent-level effects, region-specific and slowly changing seasonal
patterns and an autoregressive proper conditional autoregressive
spatio-temporal field. Low-frequency totals are met exactly, parent totals
are met up to a tolerance calibrated from the data, and partially observed
high-frequency values can be used as anchors. Inference uses the Laplace
approximation of 'TMB' (Kristensen et al. 2016,
<doi:10.18637/jss.v070.i05>) and draws from the joint Gaussian
approximation give intervals for every region and period. Benchmark
methods are included: pro rata, parent pattern, and Chow-Lin (Chow and Lin
1971, <doi:10.2307/1928739>) and Denton-Cholette (Denton 1971,
<doi:10.1080/01621459.1971.10482227>) disaggregation via 'tempdisagg',
each followed by two-way RAS reconciliation (iterative proportional
fitting).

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
