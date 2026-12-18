%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  rwhiterabbit
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Privacy-Preserving Clinical Source Data Profiler for 'OMOP'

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
Profiles clinical and administrative healthcare source datasets to support
Observational Health Data Sciences and Informatics ('OHDSI') Observational
Medical Outcomes Partnership ('OMOP') Common Data Model ('CDM') extract,
transform, and load workflows. Powered by out-of-core 'DuckDB' and 'DBI'
database pushdown, wr_scan_files() and wr_scan_db() inspect
comma-separated values (CSV), tab-separated values (TSV), 'Parquet', and
relational database tables without loading raw patient records into 'R'
memory. Built-in privacy controls detect international hospital account
numbers, unique identifiers, national health numbers, and personally
identifiable information ('PII') while enforcing k-anonymity cell
suppression across all frequency summaries. Exports compatible 'Excel'
scan reports, machine-readable 'JavaScript' Object Notation (JSON)
codebooks, offline HyperText Markup Language (HTML) profiles, synthetic
datasets via wr_generate_fake_data(), and de-identified terminology
extracts via wr_extract_terms() in Simple Standard for Sharing Ontological
Mappings ('SSSOM') workflows.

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
