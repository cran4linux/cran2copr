%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  fhirviews
%global packver   0.5.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.5.1
Release:          1%{?dist}%{?buildtag}
Summary:          HL7 FHIR Client and SQL on FHIR View Engine

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-httr2 >= 1.0.0
BuildRequires:    R-CRAN-cli 
BuildRequires:    R-CRAN-jsonlite 
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-tools 
BuildRequires:    R-CRAN-V8 
Requires:         R-CRAN-httr2 >= 1.0.0
Requires:         R-CRAN-cli 
Requires:         R-CRAN-jsonlite 
Requires:         R-CRAN-rlang 
Requires:         R-tools 
Requires:         R-CRAN-V8 

%description
A client for HL7 FHIR R4 servers (search with automatic paging, read,
create, update, delete, transactions and the $everything, $validate and
bulk data $export operations, with SMART on FHIR OAuth2 authentication),
terminology operations ($expand, $lookup and $validate-code) to define
views with value sets, and an engine that turns FHIR resources into tables
following the SQL on FHIR ViewDefinition specification
<https://sql-on-fhir.org/>. FHIRPath expressions are evaluated with the
'fhirpath.js' library through the 'V8' package; an experimental second
engine translates views to 'DuckDB' SQL to process millions of resources
from NDJSON or Parquet files. Includes the official SQL on FHIR
conformance test suite, explicit mappings from database query results to
FHIR R4 Patient, Observation, Encounter, Condition and Immunization,
Specimen and DiagnosticReport resources, export of views to 'DuckDB', and
integration with the 'RStudio' Connections pane and addins. Documentation
is in Spanish.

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
