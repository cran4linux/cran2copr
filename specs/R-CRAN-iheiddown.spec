%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  iheiddown
%global packver   1.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          Templates and Tools for Geneva Graduate Institute Documents

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildArch:        noarch
BuildRequires:    R-CRAN-ggplot2 >= 3.4.0
BuildRequires:    R-CRAN-rlang >= 1.0.0
BuildRequires:    R-CRAN-bookdown 
BuildRequires:    R-CRAN-cli 
BuildRequires:    R-CRAN-rmarkdown 
Requires:         R-CRAN-ggplot2 >= 3.4.0
Requires:         R-CRAN-rlang >= 1.0.0
Requires:         R-CRAN-bookdown 
Requires:         R-CRAN-cli 
Requires:         R-CRAN-rmarkdown 

%description
Templates and tools for writing documents according to the conventions and
regulations of the Geneva Graduate Institute (IHEID). 'Quarto' templates
and extensions give theses, syllabi, problem sets, 'reveal.js' slides and
posters, with 'Typst' or 'LaTeX'. R Markdown output formats compile theses
and thesis chapters, as drafts or for examination, syllabi, problem sets,
'xaringan' presentations, and 'pagedown' posters. All templates can add a
statement on the use of generative AI tools, from a field in the YAML
header, with a 'Pandoc' Lua filter. The package also offers institutional
colour palettes, a 'ggplot2' theme, a word count for R Markdown documents,
and statistics on the bibliography of a document.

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
