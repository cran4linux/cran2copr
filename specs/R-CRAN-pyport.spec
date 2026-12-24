%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  pyport
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Convert 'Python' Packages into Native 'R' Packages

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.3.0
Requires:         R-core >= 4.3.0
BuildRequires:    R-CRAN-gmp >= 0.7.1
BuildRequires:    R-CRAN-treesitter >= 0.3.0
BuildRequires:    R-CRAN-pyrt >= 0.1.0
BuildRequires:    R-tools 
BuildRequires:    R-utils 
Requires:         R-CRAN-gmp >= 0.7.1
Requires:         R-CRAN-treesitter >= 0.3.0
Requires:         R-CRAN-pyrt >= 0.1.0
Requires:         R-tools 
Requires:         R-utils 

%description
Parses 'Python' source code without requiring a 'Python' installation and
converts 'Python' packages into standalone 'R' packages that run directly
in 'R'. Parsing uses an included 'tree-sitter' grammar for 'Python'
together with the 'treesitter' package, and produces an abstract syntax
tree that mirrors the 'Python' 'ast' module.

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
