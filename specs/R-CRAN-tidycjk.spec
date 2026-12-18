%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  tidycjk
%global packver   0.3.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.3.0
Release:          1%{?dist}%{?buildtag}
Summary:          Tidy Tools for Chinese, Japanese and Korean Text

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildArch:        noarch
BuildRequires:    R-CRAN-dplyr >= 1.1.0
BuildRequires:    R-CRAN-stringi 
BuildRequires:    R-CRAN-tibble 
BuildRequires:    R-utils 
Requires:         R-CRAN-dplyr >= 1.1.0
Requires:         R-CRAN-stringi 
Requires:         R-CRAN-tibble 
Requires:         R-utils 

%description
A tidy toolkit for text written in Chinese, Japanese or Korean. Most text
tooling in R assumes that words are separated by spaces, which CJK writing
does not use. 'tidycjk' segments words with a pluggable engine, with
dictionary-based segmentation for Chinese and Japanese supplied through
'ICU'; classifies characters by Unicode block; reports which script and
language a text is written in, and whether Chinese is written in
simplified or traditional characters; and turns these measurements into
tibbles. It measures display width in terminal columns, and pads,
truncates, wraps and stacks text vertically by that width. It normalises
width forms, Unicode forms and iteration marks, joins broken lines and
spaces CJK from Latin by the rules of the W3C (World Wide Web Consortium)
CSS (Cascading Style Sheets) Text modules, and strips the ruby annotations
of the Aozora Bunko corpus. It romanises in the systems asked for by name:
Hanyu Pinyin, Jyutping, Hepburn, Kunrei-shiki and the Revised Romanization
of Korean with its sound changes. It writes Bopomofo; converts between
simplified and traditional Han, old and new Japanese character forms, the
two kana syllabaries, and Hanja and Hangul; spells and reads CJK numerals;
and attaches Korean particles in the form the word takes. Radicals, stroke
counts, readings, definitions and national character lists come from the
Unicode Han Database, which is bundled. Language detection returns NA
rather than guessing when a text is written in Han characters only,
because Japanese written without kana cannot be told from Chinese by
script alone. The package makes no network requests and has no compiled
code of its own.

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
