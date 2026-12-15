%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  rthologs
%global packver   26.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          26.0
Release:          1%{?dist}%{?buildtag}
Summary:          Gene Orthologs for Model Organisms

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-dplyr >= 1.1.1
BuildRequires:    R-CRAN-cli 
BuildRequires:    R-CRAN-rlang 
Requires:         R-CRAN-dplyr >= 1.1.1
Requires:         R-CRAN-cli 
Requires:         R-CRAN-rlang 

%description
Genomic analysis frequently involves comparisons to human or mouse data.
This requires harmonization of gene names into the same gene space. The
'rthologs' R package simplifies cross-species conversion and mapping
between gene orthologs/homologs of common model organisms such as human,
mouse, rat, zebrafish, and fly. It supports gene symbols, NCBI (Entrez)
IDs, and Ensembl IDs, and works offline. The orthologs are sourced from
the Alliance of Genome Resources (AGR) <doi:10.1093/genetics/iyae049>.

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
