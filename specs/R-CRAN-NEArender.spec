%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  NEArender
%global packver   2.0.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          2.0.1
Release:          1%{?dist}%{?buildtag}
Summary:          Render Omics Profiles in Functional Network Space

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildRequires:    R-CRAN-curl 
BuildRequires:    R-CRAN-igraph 
BuildRequires:    R-CRAN-jsonlite 
BuildRequires:    R-CRAN-Matrix 
BuildRequires:    R-methods 
BuildRequires:    R-parallel 
Requires:         R-CRAN-curl 
Requires:         R-CRAN-igraph 
Requires:         R-CRAN-jsonlite 
Requires:         R-CRAN-Matrix 
Requires:         R-methods 
Requires:         R-parallel 

%description
Tools for transforming gene-level omics profiles into pathway-level scores
using methods of network enrichment (Alexeyenko et al., 2012,
<doi:10.1186/1471-2105-13-226>), random walks, over-representation,
network texture (Alexeyenko, 2026 <doi:10.64898/2026.07.12.737672>),
spectral graph analysis (Chung, 1997 <ISBN 978-0-8218-0315-8>), and
gene-set variation methods (Hänzelmann et al., 2013
<doi:10.1186/1471-2105-14-7>), with optional enrichment adjustment for
restricted gene universes (pathway enrichment of small diagnostic panels,
targeted sequencing etc.). Input uses on original gene/protein vs. sample
matrices; output is pathway vs. sample matrices, i.e. the sample dimension
is preserved. Main downstream applications of the rendered sample space
include: 1) using the pathway profiles as predictor variables, where the
advantages are dimensionality reduction and predictor robustness (Franco
et al. <doi:10.1038/s41598-019-39019-2>); 2) discovery of cancer drivers
(Petrov and Alexeyenko, 2022 <doi:10.7554/eLife.74010>); 3) differential
pathway enrichment, as a more sensitive and informative alternative
differential gene expression (Alexeyenko et al., 2022
<doi:10.21037/tlcr-22-236>). The package maintains network objects in
igraph, custom, and sparse matrix formats, parallelized computations, and
provides rich functionality for API access to pathway and network
databases as well as gene/protein ID management and compatibility.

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
