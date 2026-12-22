%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  surveyIDmasker
%global packver   0.3.3
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.3.3
Release:          1%{?dist}%{?buildtag}
Summary:          Mask Participant Identifiers in Survey Exports

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildArch:        noarch
BuildRequires:    R-CRAN-countrycode 
BuildRequires:    R-CRAN-curl 
BuildRequires:    R-CRAN-digest 
BuildRequires:    R-CRAN-haven 
BuildRequires:    R-CRAN-maps 
BuildRequires:    R-CRAN-openssl 
BuildRequires:    R-CRAN-openxlsx 
BuildRequires:    R-CRAN-readr 
BuildRequires:    R-CRAN-readxl 
BuildRequires:    R-tools 
BuildRequires:    R-datasets 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-CRAN-countrycode 
Requires:         R-CRAN-curl 
Requires:         R-CRAN-digest 
Requires:         R-CRAN-haven 
Requires:         R-CRAN-maps 
Requires:         R-CRAN-openssl 
Requires:         R-CRAN-openxlsx 
Requires:         R-CRAN-readr 
Requires:         R-CRAN-readxl 
Requires:         R-tools 
Requires:         R-datasets 
Requires:         R-stats 
Requires:         R-utils 

%description
Replaces participant identifiers in survey data files ('Prolific',
'CloudResearch Connect' and 'MTurk' IDs, IP addresses, locations, emails,
phone numbers) with codes prefixed by "MSK", made by encrypting each value
with a private key (AES-256). Data can be shared without disclosing
identities while repeated participants remain recognizable, also across
several files masked with the same key, and the authors, who keep the key,
can turn the codes back into the original identifiers. Locations and IP
addresses can keep their country (and US state). Reads and writes CSV,
'SPSS' (.sav), 'Stata' (.dta) and 'Excel' (.xlsx) files, every sheet
included, such as exports from 'Qualtrics' or 'Credamo' and lab data
files, keeping header rows and variable labels. Each run writes a report
of what was masked, which can get a trusted timestamp from a public
timestamping service (RFC 3161 standard), so that anyone can check with
verify_report() that the report and the masked files have not changed
since.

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
