%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  missr
%global packver   2.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          2.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Test Missing Data Mechanisms (MCAR, MAR, MNAR)

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5
Requires:         R-core >= 3.5
BuildArch:        noarch
BuildRequires:    R-CRAN-lifecycle 
BuildRequires:    R-CRAN-norm 
BuildRequires:    R-splines 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-tibble 
Requires:         R-CRAN-lifecycle 
Requires:         R-CRAN-norm 
Requires:         R-splines 
Requires:         R-stats 
Requires:         R-CRAN-tibble 

%description
Test whether missing data are missing completely at random (MCAR), missing
at random (MAR), or missing not at random (MNAR), with plain-English
verdicts. MCAR is tested with Little's test (Little 1988)
<doi:10.1080/01621459.1988.10478722>. MAR and MNAR cannot be told apart
from the data alone, so the MAR tests rest on stated assumptions: a
logistic missingness model for the score test of Wang, Lu and Liu (2023)
<doi:10.1111/biom.13666>, and optionally a user-named instrumental
variable after Breunig (2019) <doi:10.1080/07350015.2017.1302879>. A
single function runs both checks and reports which mechanism the data are
most consistent with. Includes benchmark datasets with known missing data
mechanisms.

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
