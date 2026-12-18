%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  llmClassificR
%global packver   0.2.5
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.5
Release:          1%{?dist}%{?buildtag}
Summary:          Text Classification with Large Language Models

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-withr >= 2.5.0
BuildRequires:    R-CRAN-httr2 >= 1.1.1
BuildRequires:    R-CRAN-reticulate 
BuildRequires:    R-CRAN-jsonlite 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-cluster 
BuildRequires:    R-utils 
BuildRequires:    R-graphics 
BuildRequires:    R-grDevices 
BuildRequires:    R-CRAN-callr 
BuildRequires:    R-CRAN-clue 
Requires:         R-CRAN-withr >= 2.5.0
Requires:         R-CRAN-httr2 >= 1.1.1
Requires:         R-CRAN-reticulate 
Requires:         R-CRAN-jsonlite 
Requires:         R-stats 
Requires:         R-CRAN-cluster 
Requires:         R-utils 
Requires:         R-graphics 
Requires:         R-grDevices 
Requires:         R-CRAN-callr 
Requires:         R-CRAN-clue 

%description
A toolkit for text classification with large language models (LLMs), from
bag-of-words baselines to general-purpose classification models. Provides
batch zero-shot classification with LLMs served by 'Groq' (direct,
few-shot, chain-of-thought, JSON, strict JSON Schema, multi-model
ensemble, self-consistency, scoring, and LLM-as-judge), classification
with the 'Jev' model of 'TypeSafe' from pure R, embedding extraction
through the 'Voyage AI' and 'Jina AI' services and from local 'Hugging
Face' transformer models, a do-it-yourself 'Jev'-like classifier built
from label descriptions, calibration tools (expected calibration error,
Brier score, reliability diagrams, temperature and Platt scaling),
bag-of-words baselines, learning curves and linear probes,
retrieval-augmented generation (RAG), synthetic data generation and
quality checks, and unsupervised text classification with Exploratory
Graph Analysis (EGA; Golino and Epskamp, 2017,
<doi:10.1371/journal.pone.0174035>), including a prime-weight encoding of
the networks estimated from every layer of a transformer.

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
