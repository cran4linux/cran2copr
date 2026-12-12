%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  SeMiLLa
%global packver   2.12.6
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          2.12.6
Release:          1%{?dist}%{?buildtag}
Summary:          Drafting and Auditing Psychometric Items with Large Language Models

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.0.0
Requires:         R-core >= 4.0.0
BuildArch:        noarch
BuildRequires:    R-CRAN-reticulate 
BuildRequires:    R-CRAN-jsonlite 
BuildRequires:    R-CRAN-psych 
BuildRequires:    R-CRAN-ggplot2 
BuildRequires:    R-CRAN-httr 
BuildRequires:    R-CRAN-lavaan 
BuildRequires:    R-CRAN-MASS 
BuildRequires:    R-parallel 
BuildRequires:    R-CRAN-digest 
BuildRequires:    R-grid 
BuildRequires:    R-stats 
BuildRequires:    R-tools 
BuildRequires:    R-utils 
Requires:         R-CRAN-reticulate 
Requires:         R-CRAN-jsonlite 
Requires:         R-CRAN-psych 
Requires:         R-CRAN-ggplot2 
Requires:         R-CRAN-httr 
Requires:         R-CRAN-lavaan 
Requires:         R-CRAN-MASS 
Requires:         R-parallel 
Requires:         R-CRAN-digest 
Requires:         R-grid 
Requires:         R-stats 
Requires:         R-tools 
Requires:         R-utils 

%description
Drafts psychometric scale items from a psychological construct with Large
Language Models (LLMs) and audits them before any data are collected. It
derives a working definition and dimensions from the model's knowledge,
from user input or from 'PubMed' and 'Semantic Scholar' abstracts; writes
items; obtains text embeddings; and checks whether items of the same
dimension group together by ensemble clustering of those embeddings
(semantic separability, after Voss, Wu, Javalagi and Kell (2026)
<doi:10.1177/00131644261430762>; not factor analysis of responses). A
pre-administration gate simulates ordinal responses under stated
assumptions about loadings, factor correlations and social desirability,
and simulated LLM judges rate content validity with Aiken's V, Aiken
(1985) <doi:10.1177/0013164485451012>, and the score interval of Penfield
and Giacobbi (2004) <doi:10.1207/s15327841mpee0804_3>. These checks
describe the wording, not the behaviour of real respondents, and do not
replace a field study.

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
