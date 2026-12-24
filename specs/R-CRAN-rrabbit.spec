%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  rrabbit
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Privacy-Preserving Declarative 'OMOP' Mapping Workbench

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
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
Designs, validates, compiles, dry-runs, and documents Observational Health
Data Sciences and Informatics ('OHDSI') Observational Medical Outcomes
Partnership ('OMOP') Common Data Model ('CDM') extract, transform, and
load specifications without requiring 'Java'. Replacing the 'OHDSI'
'Rabbit-in-a-Hat' desktop tool, rrh_read_scan_report() and
rrh_suggest_mappings() ingest source profiling reports and propose 'CDM'
v5.4, v5.3, Medical Imaging 'CDM', and Stem Table mappings with
bidirectional 'Rabbit-in-a-Hat' compressed 'JavaScript' Object Notation
(JSON) interoperability via rrh_read_riah() and rrh_write_riah(). Built-in
governance via rrh_plan_dag() and rrh_validate_spec() verifies Directed
Acyclic Graph (DAG) table ordering, required non-null columns, and
personally identifiable information exposure in source-value fields before
execution. Zero-dependency multi-dialect Structured Query Language (SQL)
via rrh_compile_sql(), 'dplyr' and 'targets' scaffolding, local 'DuckDB'
dry-runs via rrh_dry_run(), offline hypertext markup language (HTML),
'Markdown', and rich text format documentation via rrh_write_etl_doc(),
and an optional 'Shiny' visual mapper via rrh_launch_app() complete the
workflow.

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
