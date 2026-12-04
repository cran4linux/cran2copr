%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  flexsynth
%global packver   0.3.6
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.3.6
Release:          1%{?dist}%{?buildtag}
Summary:          Flexible Synthetic Data for Relational and Temporal Data

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1
Requires:         R-core >= 4.1
BuildArch:        noarch
BuildRequires:    R-graphics 
BuildRequires:    R-grDevices 
BuildRequires:    R-parallel 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-graphics 
Requires:         R-grDevices 
Requires:         R-parallel 
Requires:         R-stats 
Requires:         R-utils 

%description
Generates utility-oriented synthetic data for flat, nested, longitudinal,
and relational multi-table schemas in 'R', including tree-linked
hierarchies, Star schemas, Fan schemas, Snowflake chains, associative
bridges, and Diamond foreign-key directed acyclic graphs, with native
support for Date, POSIXct, POSIXlt, difftime, and hms columns. The default
engine uses sequential conditional synthesis via Classification and
Regression Trees (CART) as in Nowok, Raab, and Dibben (2016)
<doi:10.18637/jss.v074.i11>, random forests, and generalised linear
models; an opt-in differentially private (DP) engine implements
person-level (epsilon, delta) mechanisms including AIM-style adaptive
selection (McKenna et al. 2022) <doi:10.14778/3551793.3551817> and records
exact budget accounting. Synthetic output is not anonymisation, and
empirical utility and disclosure-risk diagnostics are descriptive.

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
