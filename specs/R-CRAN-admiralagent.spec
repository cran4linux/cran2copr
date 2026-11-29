%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  admiralagent
%global packver   0.1.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.1
Release:          1%{?dist}%{?buildtag}
Summary:          Spec-Driven ADaM Code Generation with LLM-Translated Layers

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1
Requires:         R-core >= 4.1
BuildArch:        noarch
BuildRequires:    R-CRAN-glue 
BuildRequires:    R-CRAN-jsonlite 
BuildRequires:    R-CRAN-digest 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-CRAN-glue 
Requires:         R-CRAN-jsonlite 
Requires:         R-CRAN-digest 
Requires:         R-stats 
Requires:         R-utils 

%description
Translates Pinnacle 21 (P21)-style ADaM (Analysis Data Model)
specifications into executable 'admiral' code with validation comments. An
LLM (large language model, optional, via 'ellmer') maps each spec
variable's free-text derivation onto a closed vocabulary of derivation
layers (a structured JSON intermediate representation (IR)); a
deterministic compiler renders the IR into 'admiral'/'metatools' code with
'CHECK' validation comments and writes provenance sidecars. Ships with a
zero-dependency rule-based classifier as baseline and fallback; the LLM
never writes R code directly and all model output is validated against the
closed vocabulary before use. The specification structure follows the
CDISC (Clinical Data Interchange Standards Consortium) Analysis Data Model
standard <https://www.cdisc.org/standards/foundational/adam>.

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
