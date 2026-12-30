%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  FixSeqMTP
%global packver   0.1.2
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.2
Release:          1%{?dist}%{?buildtag}
Summary:          Fixed Sequence Multiple Testing Procedures

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildArch:        noarch

%description
Several generalized / directional Fixed Sequence Multiple Testing
Procedures (FSMTPs) are developed for testing a sequence of pre-ordered
hypotheses while controlling the FWER, FDR and Directional Error (mdFWER).
All three FWER controlling generalized FSMTPs are designed under arbitrary
dependence, which allow any number of acceptances. Two FDR controlling
generalized FSMTPs are respectively designed under arbitrary dependence
and independence, which allow more but a given number of acceptances. Two
mdFWER controlling directional FSMTPs are respectively designed under
arbitrary dependence and independence, which can also make directional
decisions based on the signs of the test statistics. The main functions
for each proposed generalized / directional FSMTPs are designed to
calculate adjusted p-values and critical values, respectively. For users'
convenience, the functions also provide the output option for printing
decision rules.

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
