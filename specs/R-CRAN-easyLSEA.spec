%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  easyLSEA
%global packver   0.3.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.3.0
Release:          1%{?dist}%{?buildtag}
Summary:          Structure-Aware Lipid Set Enrichment Analysis

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-ggplot2 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-withr 
Requires:         R-CRAN-ggplot2 
Requires:         R-stats 
Requires:         R-utils 
Requires:         R-CRAN-withr 

%description
Lipid set enrichment analysis (LSEA) for lipidomics data that follows
lipid structure. A logged quality-control step removes internal standards
and duplicate measurements and separates ether from diacyl lipids. Lipid
classes and LIPID MAPS categories are tested with one pre-specified
primary engine: preranked 'fgsea' for a differential-analysis table, or
'limma' camera, which accounts for correlation between lipids, when
sample-level data are supplied; a Kolmogorov-Smirnov test is reported as a
sensitivity analysis. Fatty acyl chains are analysed at the biologically
variable position of each class (sn-2 for phosphatidylcholine and
phosphatidylethanolamine, N-acyl for sphingolipids), with lipid-level
permutation tests for chain-length and unsaturation trends, and
structure-defined sets (linkage, sphingoid base, chain features) are
tested within their parent group. Methods text, figure legends and a
reproduction script are generated in English and Spanish. Methods are
based on Subramanian et al. (2005) <doi:10.1073/pnas.0506580102>,
Korotkevich et al. (2021) <doi:10.1101/060012> and Wu and Smyth (2012)
<doi:10.1093/nar/gks461>.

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
