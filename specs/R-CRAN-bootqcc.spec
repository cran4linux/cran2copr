%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  bootqcc
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Parametric Bootstrap Control Charts for Any Distribution

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.0.0
Requires:         R-core >= 4.0.0
BuildArch:        noarch
BuildRequires:    R-graphics 
BuildRequires:    R-stats 
Requires:         R-graphics 
Requires:         R-stats 

%description
Builds Phase I control limits for a quantile (or any user-defined
statistic) of an arbitrary parametric distribution by parametric bootstrap
with maximum likelihood estimation, then evaluates the chart through Monte
Carlo estimates of the average run length (ARL). The distribution can be
any family with d/q/r functions, whether built into R or defined by the
user, so the same code serves Weibull, gamma, Kumaraswamy, Lindley-type
and other lifetime models. Phase II monitoring of new samples is
supported, and limits can be built from raw Phase I data with a correction
for the effect of parameter estimation. The methods use the parametric
bootstrap of Efron (1979) <doi:10.1214/aos/1176344552> and Efron and
Tibshirani (1993, ISBN:9780412042317), percentile charts for lifetime data
as in Padgett and Spurrier (1990) <doi:10.1080/00224065.1990.11979260>,
the Lindley Geometric percentile chart of Al-Lami, Jabbari Khamnei and
Heydari (2025) <doi:10.1371/journal.pone.0316449>, and the bootstrap
treatment of estimation error of Gandy and Kvaloy (2013)
<doi:10.48550/arXiv.1111.4180>.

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
