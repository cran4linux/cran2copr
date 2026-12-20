%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  simling
%global packver   0.2.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.0
Release:          1%{?dist}%{?buildtag}
Summary:          Simulated Linguistic Data for Teaching and Learning Statistics

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5
Requires:         R-core >= 3.5
BuildArch:        noarch
BuildRequires:    R-CRAN-tibble 
Requires:         R-CRAN-tibble 

%description
Simulated data sets for teaching and learning statistics in linguistics,
from phonetics, phonology, prosody, psycholinguistics, syntax, morphology,
semantics and pragmatics, conversation analysis, corpus linguistics,
sociolinguistics, dialectology, bilingualism, second language research,
language acquisition, clinical linguistics, sign language, forensic speech
science, historical linguistics, language evolution and typology, and from
languages including German, Italian, Portuguese, Spanish, Hungarian,
Mandarin, Cantonese, Korean and German Sign Language. Responses include
continuous measures, reaction times, binary and multi-category outcomes,
ratings, counts, censored ages, effect sizes, eye-tracking and
electroencephalography (EEG) measures and time series, in data sets from
18 to over 20,000 rows, plus one messy export for data cleaning. Each help
page states the true model the data were simulated from, so students can
check whether their analysis recovers it; the simulation code is in the
source repository. Researchers planning a study can use the data sets to
see what a type of data looks like and to try out its analysis before
collecting their own. A function lists the data sets by branch, language,
size and response.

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
