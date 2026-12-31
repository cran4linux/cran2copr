%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  ixplorer
%global packver   0.2.2
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.2
Release:          1%{?dist}%{?buildtag}
Summary:          Easy DataOps for R Users

License:          AGPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.4
Requires:         R-core >= 3.4
BuildArch:        noarch
BuildRequires:    R-CRAN-lubridate >= 1.7.4
BuildRequires:    R-CRAN-gert >= 1.5.0
BuildRequires:    R-CRAN-stringr >= 1.4.0
BuildRequires:    R-CRAN-shiny >= 1.3.2
BuildRequires:    R-CRAN-keyring >= 1.3.0
BuildRequires:    R-CRAN-RColorBrewer >= 1.1.2
BuildRequires:    R-CRAN-kableExtra >= 1.1.0
BuildRequires:    R-CRAN-dplyr >= 0.8.1
BuildRequires:    R-CRAN-purrr >= 0.3.4
BuildRequires:    R-CRAN-shinyWidgets >= 0.2.1
BuildRequires:    R-CRAN-shiny.i18n >= 0.2.0
BuildRequires:    R-CRAN-miniUI >= 0.1.1.1
BuildRequires:    R-CRAN-gitear >= 0.0.2
BuildRequires:    R-methods 
Requires:         R-CRAN-lubridate >= 1.7.4
Requires:         R-CRAN-gert >= 1.5.0
Requires:         R-CRAN-stringr >= 1.4.0
Requires:         R-CRAN-shiny >= 1.3.2
Requires:         R-CRAN-keyring >= 1.3.0
Requires:         R-CRAN-RColorBrewer >= 1.1.2
Requires:         R-CRAN-kableExtra >= 1.1.0
Requires:         R-CRAN-dplyr >= 0.8.1
Requires:         R-CRAN-purrr >= 0.3.4
Requires:         R-CRAN-shinyWidgets >= 0.2.1
Requires:         R-CRAN-shiny.i18n >= 0.2.0
Requires:         R-CRAN-miniUI >= 0.1.1.1
Requires:         R-CRAN-gitear >= 0.0.2
Requires:         R-methods 

%description
Create and view tickets in 'gitea', a self-hosted git service
<https://gitea.io>, using an 'RStudio' addin, and use helper functions to
publish documentation and use git.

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
