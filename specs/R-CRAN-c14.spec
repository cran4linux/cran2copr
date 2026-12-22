%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  c14
%global packver   0.2.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.1
Release:          1%{?dist}%{?buildtag}
Summary:          Tidy Radiocarbon Data

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-era >= 0.4.0
BuildRequires:    R-CRAN-vctrs >= 0.3.3
BuildRequires:    R-CRAN-Rdpack 
BuildRequires:    R-CRAN-controller 
BuildRequires:    R-CRAN-furrr 
BuildRequires:    R-CRAN-mathjaxr 
BuildRequires:    R-methods 
BuildRequires:    R-CRAN-pillar 
BuildRequires:    R-CRAN-purrr 
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-stringr 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-zeallot 
Requires:         R-CRAN-era >= 0.4.0
Requires:         R-CRAN-vctrs >= 0.3.3
Requires:         R-CRAN-Rdpack 
Requires:         R-CRAN-controller 
Requires:         R-CRAN-furrr 
Requires:         R-CRAN-mathjaxr 
Requires:         R-methods 
Requires:         R-CRAN-pillar 
Requires:         R-CRAN-purrr 
Requires:         R-CRAN-rlang 
Requires:         R-stats 
Requires:         R-CRAN-stringr 
Requires:         R-utils 
Requires:         R-CRAN-zeallot 

%description
Incorporate radiocarbon dating into a tidy data analysis workflow.
Provides classes and functions for radiocarbon data that fit nicely in
tables and work well with pipes and 'dplyr' verbs. These include direct
support for the most common tasks when working with radiocarbon data—
calibrating, summarising, aggregating and plotting radiocarbon dates—as
well as conversion methods for combining specialised methods provided by
other packages ('rcarbon', 'BChron', 'oxcAAR') in the same analysis.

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
