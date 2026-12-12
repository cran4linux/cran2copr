%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  pons
%global packver   0.1.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.1
Release:          1%{?dist}%{?buildtag}
Summary:          Interface to Microsoft Word and Excel

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.6.0
Requires:         R-core >= 4.6.0
BuildArch:        noarch
BuildRequires:    R-CRAN-bedrock 
BuildRequires:    R-grDevices 
BuildRequires:    R-CRAN-pharos 
BuildRequires:    R-CRAN-readxl 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-writexl 
Requires:         R-CRAN-bedrock 
Requires:         R-grDevices 
Requires:         R-CRAN-pharos 
Requires:         R-CRAN-readxl 
Requires:         R-stats 
Requires:         R-utils 
Requires:         R-CRAN-writexl 

%description
Connects R to Microsoft Word and Excel on Windows through the Component
Object Model. Content of most common R classes can be written into a
running Word document, bookmarks can be created, renamed, located and
refilled, and whole reports can therefore be updated in place rather than
rebuilt. On the Excel side, the selected range - including disjoint
multi-area selections - is read back into a data frame, matrix, list or
table, either directly or through an interactive dialog, and R objects can
be sent the other way for inspection in a spreadsheet. The package
supplies the Office interface used by the 'DescToolsX' ecosystem. Requires
Windows, a local Microsoft Office installation and the package
'RDCOMClient', which is not on CRAN; see the Additional_repositories
field.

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
