%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  SAShiny
%global packver   0.4.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.4.1
Release:          1%{?dist}%{?buildtag}
Summary:          Use Unchanged 'SAS' Programs as the Server of 'Shiny' Applications

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1
Requires:         R-core >= 4.1
BuildArch:        noarch
BuildRequires:    R-CRAN-callr 
BuildRequires:    R-CRAN-cli 
BuildRequires:    R-CRAN-jsonlite 
BuildRequires:    R-CRAN-jsonvalidate 
BuildRequires:    R-CRAN-lifecycle 
BuildRequires:    R-CRAN-openssl 
BuildRequires:    R-stats 
BuildRequires:    R-tools 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-yaml 
Requires:         R-CRAN-callr 
Requires:         R-CRAN-cli 
Requires:         R-CRAN-jsonlite 
Requires:         R-CRAN-jsonvalidate 
Requires:         R-CRAN-lifecycle 
Requires:         R-CRAN-openssl 
Requires:         R-stats 
Requires:         R-tools 
Requires:         R-utils 
Requires:         R-CRAN-yaml 

%description
Pairs an unmodified 'SAS' program with a declarative 'YAML' sidecar
contract so that 'SAS' performs the analysis while 'Shiny' renders the
user interface. The contract declares typed inputs, which are validated
and safely passed to 'SAS' as macro variables, and outputs such as
datasets, 'ODS' graphics, listings, logs and downloads. Programs run only
on a live 'SAS' 9.4, 'SAS Viya' or 'SAS OnDemand for Academics' system,
reached through 'SASPy'; users must hold a valid licence for that system
and acknowledge this before a run. Apps can be published to 'Posit
Connect' with 'rsconnect'. The name, pronounced like 'Sashini' (moon),
reflects 'SAS' plus 'Shiny'. 'SAS' is a registered trademark of SAS
Institute Inc. and 'Shiny' is a registered trademark of Posit Software,
PBC; this package is not affiliated with or endorsed by either company.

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
