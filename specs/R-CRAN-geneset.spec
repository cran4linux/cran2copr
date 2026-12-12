%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  geneset
%global packver   1.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          Get Gene Sets for Gene Enrichment Analysis

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.0.0
Requires:         R-core >= 4.0.0
BuildArch:        noarch
BuildRequires:    R-CRAN-digest 
BuildRequires:    R-CRAN-RCurl 
BuildRequires:    R-CRAN-fst 
BuildRequires:    R-CRAN-jsonlite 
Requires:         R-CRAN-digest 
Requires:         R-CRAN-RCurl 
Requires:         R-CRAN-fst 
Requires:         R-CRAN-jsonlite 

%description
Retrieves versioned gene sets for enrichment analysis from 'Gene Ontology'
(Gene Ontology Consortium (2004) <doi:10.1093/nar/gkh036>), 'KEGG'
(Kanehisa and Goto (2000) <doi:10.1093/nar/28.1.27>), 'Reactome' (Croft et
al. (2011) <doi:10.1093/nar/gkq1018>), 'WikiPathways' (Martens et al.
(2021) <doi:10.1093/nar/gkaa1024>), 'MSigDB' (Liberzon et al. (2015)
<doi:10.1016/j.cels.2015.12.004>), 'Enrichr' (Kuleshov et al. (2016)
<doi:10.1093/nar/gkw377>), and 'MeSH' (Dhammi and Kumar (2014)
<doi:10.4103/0019-5413.139827>). Also provides sets from 'Complex Portal'
(Meldal et al. (2015) <doi:10.1093/nar/gku975>), 'InterPro' (Blum et al.
(2025) <doi:10.1093/nar/gkae1082>), 'Rhea' (Bansal et al. (2022)
<doi:10.1093/nar/gkab1016>), 'STRING' (Szklarczyk et al. (2025)
<doi:10.1093/nar/gkae1113>), 'Bgee' (Bastian et al. (2021)
<doi:10.1093/nar/gkaa793>), the 'Human Protein Atlas' (Uhlén et al. (2015)
<doi:10.1126/science.1260419>), 'Disease Ontology' (Schriml et al. (2012)
<doi:10.1093/nar/gkr972>), 'DisGeNET' (Piñero et al. (2017)
<doi:10.1093/nar/gkw943>), the 'Network of Cancer Genes' (Repana et al.
(2019) <doi:10.1186/s13059-018-1612-0>), 'Human Phenotype Ontology'
(Köhler et al. (2014) <doi:10.1093/nar/gkt1026>), 'Orphadata' (FAIRsharing
Team (2024) <doi:10.25504/fairsharing.d1a667>, 'Orphadata Science'
<https://sciences.orphadata.com/>), and 'COVID-19' (Kuleshov et al. (2020)
<doi:10.1016/j.patter.2020.100090>) expression signatures. Users can
search supported organisms and releases, import custom gene sets, and
build gene sets from gene-to-term annotations.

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
