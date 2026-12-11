%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  promis2eq5d
%global packver   0.1.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.1
Release:          1%{?dist}%{?buildtag}
Summary:          Map 'PROMIS' Profiles to 'EQ-5D' Utilities with Uncertainty

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-eq5d >= 0.17.0
BuildRequires:    R-splines 
BuildRequires:    R-stats 
BuildRequires:    R-tools 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-withr 
Requires:         R-CRAN-eq5d >= 0.17.0
Requires:         R-splines 
Requires:         R-stats 
Requires:         R-tools 
Requires:         R-utils 
Requires:         R-CRAN-withr 

%description
Predicts 'EQ-5D-5L' utilities and dimension responses from 'PROMIS-29'
health survey profiles for any country value set in the 'eq5d' package.
Supports mean, individual-draw and cohort-draw prediction modes. The
models are trained on the data of Fischer (2021) <doi:10.7910/DVN/FNYYQR>.
Direct methods include censored least absolute deviations (Powell (1984)
<doi:10.1016/0304-4076(84)90004-6>) and the specification of Klapproth et
al. (2020) <doi:10.1186/s12955-020-01629-0>; prediction intervals follow
the CV+ method of Barber et al. (2021) <doi:10.1214/20-AOS1965>.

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
