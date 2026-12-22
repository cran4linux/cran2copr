%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  rjd3production
%global packver   1.3.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.3.0
Release:          1%{?dist}%{?buildtag}
Summary:          Automate Production of Seasonally Adjusted Data with 'JDemetra+' and R

License:          EUPL
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.2.0
Requires:         R-core >= 4.2.0
BuildArch:        noarch
BuildRequires:    R-CRAN-rjd3providers >= 3.10.0
BuildRequires:    R-CRAN-rjd3toolkit >= 3.10.0
BuildRequires:    R-CRAN-rjd3workspace >= 3.10.0
BuildRequires:    R-CRAN-rjd3x13 >= 3.10.0
BuildRequires:    R-CRAN-rjd3jars >= 0.0.7
BuildRequires:    R-CRAN-checkmate 
BuildRequires:    R-CRAN-date4ts 
BuildRequires:    R-CRAN-dygraphs 
BuildRequires:    R-CRAN-flextable 
BuildRequires:    R-CRAN-lintr 
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-CRAN-shiny 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-TBox 
BuildRequires:    R-CRAN-tidyr 
BuildRequires:    R-tools 
BuildRequires:    R-CRAN-usethis 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-yaml 
BuildRequires:    R-CRAN-zoo 
Requires:         R-CRAN-rjd3providers >= 3.10.0
Requires:         R-CRAN-rjd3toolkit >= 3.10.0
Requires:         R-CRAN-rjd3workspace >= 3.10.0
Requires:         R-CRAN-rjd3x13 >= 3.10.0
Requires:         R-CRAN-rjd3jars >= 0.0.7
Requires:         R-CRAN-checkmate 
Requires:         R-CRAN-date4ts 
Requires:         R-CRAN-dygraphs 
Requires:         R-CRAN-flextable 
Requires:         R-CRAN-lintr 
Requires:         R-CRAN-rlang 
Requires:         R-CRAN-shiny 
Requires:         R-stats 
Requires:         R-CRAN-TBox 
Requires:         R-CRAN-tidyr 
Requires:         R-tools 
Requires:         R-CRAN-usethis 
Requires:         R-utils 
Requires:         R-CRAN-yaml 
Requires:         R-CRAN-zoo 

%description
A comprehensive tool for setting up production processes of seasonally
adjusted data, using 'JDemetra+' (version 3) and 'rjdverse' packages. This
includes setting up a new working environment, creating and selecting
calendar regressors, customizing specifications (including calendar
regressors and outliers) at a workspace level, making a workspace readable
by the 'cruncher' and the Graphical user Interface, removing non
significant outliers, and comparing workspaces.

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
