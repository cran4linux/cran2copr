%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  croissant
%global packver   0.0.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.0.1
Release:          1%{?dist}%{?buildtag}
Summary:          Read, Write, and Validate Croissant Dataset Metadata

License:          BSD_3_clause + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-data.table 
BuildRequires:    R-CRAN-jsonlite 
BuildRequires:    R-methods 
BuildRequires:    R-CRAN-openssl 
BuildRequires:    R-CRAN-rtemis.core 
BuildRequires:    R-CRAN-S7 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-CRAN-data.table 
Requires:         R-CRAN-jsonlite 
Requires:         R-methods 
Requires:         R-CRAN-openssl 
Requires:         R-CRAN-rtemis.core 
Requires:         R-CRAN-S7 
Requires:         R-stats 
Requires:         R-utils 

%description
Reads, writes, and validates Croissant metadata, the MLCommons vocabulary
for describing machine learning datasets in JSON for Linked Data
(JSON-LD), described in Akhtar et al. (2024)
<doi:10.1145/3650203.3663326>. Croissant 1.0 and 1.1 documents are
represented as 'S7' objects and written back as JSON-LD. Validation
reports the errors and warnings of each node. Record sets are read as
tables from CSV, TSV, JSON, JSON Lines, and Parquet files, local or
remote, including files in zip and tar archives, with checksum
verification. Metadata can be generated from a data frame. For datasets on
the 'Hugging Face Hub', the metadata the Hub generates is read, and record
sets are read as tables from the dataset's files.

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
