%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  scholid
%global packver   0.3.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.3.0
Release:          1%{?dist}%{?buildtag}
Summary:          Scholarly and Academic Identifier Utilities

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildArch:        noarch

%description
Detects, normalizes, classifies, and extracts scholarly identifier
strings, locates them in free text, gives keys for comparing and
deduplicating them, and writes them as resolver URLs, CURIEs, or arXiv
DOIs. Provides lightweight, dependency-free helpers for identifier types
including DOIs, ORCID iDs, ISBNs, ISSNs, arXiv and PubMed identifiers, ROR
and ISNI, OpenAlex and ADS bibcodes, RRID, ARK, SWHID, and selected
life-science accessions (UniProt, RefSeq, SRA, GEO, BioProject, and genome
assemblies). Functions are vectorized, predictable, and suitable as
low-level building blocks for other R packages and data workflows. Use
'scholid_types()' for the authoritative type list. For online lookup,
conversion, metadata retrieval, and linked identifier discovery, see
'scholidonline'.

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
