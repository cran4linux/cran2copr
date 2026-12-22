%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  dataviewR
%global packver   1.2.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.2.0
Release:          1%{?dist}%{?buildtag}
Summary:          An Interactive and Feature-Rich Data Viewer

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.2.0
Requires:         R-core >= 4.2.0
BuildArch:        noarch
BuildRequires:    R-CRAN-dplyr >= 1.2.0
BuildRequires:    R-CRAN-shiny >= 1.11.1
BuildRequires:    R-CRAN-forcats >= 1.0.0
BuildRequires:    R-CRAN-shinyjs 
BuildRequires:    R-CRAN-DT 
BuildRequires:    R-CRAN-shinyWidgets 
BuildRequires:    R-CRAN-labelled 
BuildRequires:    R-CRAN-stringr 
BuildRequires:    R-CRAN-purrr 
BuildRequires:    R-CRAN-tibble 
BuildRequires:    R-CRAN-datamods 
BuildRequires:    R-CRAN-htmlwidgets 
BuildRequires:    R-CRAN-callr 
BuildRequires:    R-CRAN-rstudioapi 
BuildRequires:    R-CRAN-writexl 
BuildRequires:    R-CRAN-tidyselect 
Requires:         R-CRAN-dplyr >= 1.2.0
Requires:         R-CRAN-shiny >= 1.11.1
Requires:         R-CRAN-forcats >= 1.0.0
Requires:         R-CRAN-shinyjs 
Requires:         R-CRAN-DT 
Requires:         R-CRAN-shinyWidgets 
Requires:         R-CRAN-labelled 
Requires:         R-CRAN-stringr 
Requires:         R-CRAN-purrr 
Requires:         R-CRAN-tibble 
Requires:         R-CRAN-datamods 
Requires:         R-CRAN-htmlwidgets 
Requires:         R-CRAN-callr 
Requires:         R-CRAN-rstudioapi 
Requires:         R-CRAN-writexl 
Requires:         R-CRAN-tidyselect 

%description
Provides an interactive viewer for 'data.frame', 'tibble' and 'data.table'
objects using 'shiny' <https://shiny.posit.co/> and 'DT'
<https://rstudio.github.io/DT/>. It supports complex filtering, column
selection, and automatic generation of reproducible 'dplyr'
<https://dplyr.tidyverse.org/> code for data manipulation. The package is
designed for ease of use in data exploration and reporting workflows.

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
