%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  rusagi
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Privacy-Preserving Terminology Mapper for 'OMOP' Vocabularies

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildArch:        noarch
BuildRequires:    R-CRAN-DBI 
BuildRequires:    R-CRAN-duckdb 
BuildRequires:    R-CRAN-jsonlite 
BuildRequires:    R-stats 
BuildRequires:    R-tools 
BuildRequires:    R-utils 
Requires:         R-CRAN-DBI 
Requires:         R-CRAN-duckdb 
Requires:         R-CRAN-jsonlite 
Requires:         R-stats 
Requires:         R-tools 
Requires:         R-utils 

%description
Maps local clinical and administrative source codes to Observational
Health Data Sciences and Informatics ('OHDSI') Observational Medical
Outcomes Partnership ('OMOP') Common Data Model ('CDM') standard
vocabularies without requiring Java or external database extensions.
Powered by a built-in out-of-core 'DuckDB' and 'DBI' SQL Best Matching 25
(BM25), character trigram, and Jaro-Winkler similarity engine,
usg_build_index() and usg_map_terms() index 'ATHENA' comma-separated
values (CSV), tab-separated values (TSV), and 'Parquet' vocabulary files
while applying international clinical abbreviation expansion,
Commonwealth-to-US spelling normalization, and non-standard-to-standard
concept resolution. Built-in governance enforces zero personally
identifiable information (PII) checks before optional 'OMOPHub'
Application Programming Interface (API) escalation, three-tier clinician
review queues, and vocabulary drift detection via usg_check_drift().
Exports and imports Simple Standard for Sharing Ontological Mappings
(SSSOM) TSV files via usg_write_sssom(), 'OMOP' SOURCE_TO_CONCEPT_MAP
tables via usg_write_stcm(), 'Usagi'-compatible CSV files, and an optional
'Shiny' review workbench.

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
