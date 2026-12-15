%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  costsensitive
%global packver   0.1.2.10
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.2.10
Release:          1%{?dist}%{?buildtag}
Summary:          Cost-Sensitive Multi-Class Classification

License:          BSD_2_clause + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core

%description
Reduction-based techniques for cost-sensitive multi-class classification,
in which each observation has a different cost for classifying it into one
class, and the goal is to predict the class with the minimum expected cost
for each new observation. Implements Weighted All-Pairs (Beygelzimer, A.,
Langford, J., & Zadrozny, B., 2008, <doi:10.1007/978-0-387-79361-0_1>),
Weighted One-Vs-Rest (Beygelzimer, A., Dani, V., Hayes, T., Langford, J.,
& Zadrozny, B., 2005, <https://dl.acm.org/citation.cfm?id=1102358>) and
Regression One-Vs-Rest. Works with arbitrary classifiers taking
observation weights, or with regressors. Also implements
cost-proportionate rejection sampling for working with classifiers that
don't accept observation weights.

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
