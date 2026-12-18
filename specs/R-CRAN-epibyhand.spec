%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  epibyhand
%global packver   0.4.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.4.0
Release:          1%{?dist}%{?buildtag}
Summary:          Worked Derivations for Classical Epidemiological Measures

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.0.0
Requires:         R-core >= 4.0.0
BuildArch:        noarch
BuildRequires:    R-stats 
Requires:         R-stats 

%description
Computes classical epidemiological measures and returns the complete
worked derivation alongside the result: every intermediate quantity, the
formula, and the formula with the observed numbers substituted in.
Intended for teaching, for checking hand calculations, and for generating
worked solutions in course materials. Covers measures of association from
2 x 2 tables, stratified Mantel-Haenszel analysis, screening tests,
incidence rates from person-time, direct and indirect standardization, and
years of potential life lost. Scope is deliberately limited to methods a
student can compute by hand on paper. Methods follow Mantel and Haenszel
(1959) <doi:10.1093/jnci/22.4.719>, Greenland and Robins (1985)
<doi:10.2307/2530643>, Robins, Breslow and Greenland (1986, Biometrics 42,
311-323), Garwood (1936) <doi:10.1093/biomet/28.3-4.437>, and Breslow and
Day (1980, 1987, IARC Scientific Publications Nos. 32 and 82).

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
