%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  rpic
%global packver   0.20.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.20.0
Release:          1%{?dist}%{?buildtag}
Summary:          The 'pic' Graphics Language Rendered to SVG, PNG and PDF

License:          BSD_2_clause + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.2
Requires:         R-core >= 4.2

%description
Renders diagrams written in the 'pic' picture-drawing language (Kernighan,
1984) to SVG, PNG and PDF, using 'rpic'
<https://github.com/milkway/rpic-lang>, a reimplementation of 'pic' in
'Rust' with no system dependencies, whose grammar and behaviour follow
'dpic' by J. D. Aplevich, the reference implementation of 'pic'. Includes
a native circuit-element library modelled on his 'circuit_macros' (an
independent re-authoring), TeX math labels typeset natively, structured
compile diagnostics, and a 'knitr' language engine for inline diagrams in
'R Markdown' and 'Quarto' documents.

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
