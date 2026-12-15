%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  phylocanvas
%global packver   0.1.3
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.3
Release:          1%{?dist}%{?buildtag}
Summary:          Interactive Phylogenetic Trees Using the 'Phylocanvas' JavaScript Library

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.3.1
Requires:         R-core >= 3.3.1
BuildArch:        noarch
BuildRequires:    R-CRAN-ape >= 4.0
BuildRequires:    R-methods >= 3.3.0
BuildRequires:    R-CRAN-phylobase 
BuildRequires:    R-CRAN-htmlwidgets 
Requires:         R-CRAN-ape >= 4.0
Requires:         R-methods >= 3.3.0
Requires:         R-CRAN-phylobase 
Requires:         R-CRAN-htmlwidgets 

%description
Create and customize interactive phylogenetic trees using the
'phylocanvas' JavaScript library and the 'htmlwidgets' package. These
trees can be used directly from the R console, from 'RStudio', in Shiny
apps, and in R Markdown documents.  See <http://phylocanvas.org/> for more
information on the 'phylocanvas' library.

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
