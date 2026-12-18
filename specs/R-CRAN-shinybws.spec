%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  shinybws
%global packver   0.1.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.1
Release:          1%{?dist}%{?buildtag}
Summary:          'shiny' Application for Best-Worst Scaling Case 1

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-shinyjs >= 2.0.0
BuildRequires:    R-CRAN-gmnl >= 1.1.4
BuildRequires:    R-CRAN-support.BWS >= 0.4.6
BuildRequires:    R-CRAN-shiny 
BuildRequires:    R-CRAN-shinycssloaders 
BuildRequires:    R-CRAN-crossdes 
BuildRequires:    R-CRAN-htmltools 
BuildRequires:    R-CRAN-mlogit 
BuildRequires:    R-CRAN-DT 
BuildRequires:    R-CRAN-dplyr 
BuildRequires:    R-CRAN-tidyr 
BuildRequires:    R-CRAN-stringr 
BuildRequires:    R-CRAN-ggplot2 
BuildRequires:    R-CRAN-ggrepel 
BuildRequires:    R-CRAN-purrr 
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-CRAN-scales 
BuildRequires:    R-CRAN-forcats 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-CRAN-shinyjs >= 2.0.0
Requires:         R-CRAN-gmnl >= 1.1.4
Requires:         R-CRAN-support.BWS >= 0.4.6
Requires:         R-CRAN-shiny 
Requires:         R-CRAN-shinycssloaders 
Requires:         R-CRAN-crossdes 
Requires:         R-CRAN-htmltools 
Requires:         R-CRAN-mlogit 
Requires:         R-CRAN-DT 
Requires:         R-CRAN-dplyr 
Requires:         R-CRAN-tidyr 
Requires:         R-CRAN-stringr 
Requires:         R-CRAN-ggplot2 
Requires:         R-CRAN-ggrepel 
Requires:         R-CRAN-purrr 
Requires:         R-CRAN-rlang 
Requires:         R-CRAN-scales 
Requires:         R-CRAN-forcats 
Requires:         R-stats 
Requires:         R-utils 

%description
Provides 'shiny'-based graphical user interfaces for designing and
analyzing Best-Worst Scaling Case 1 (BWS1). It consists of five tabs:
Design for creating BWS1 choice sets; Question for collecting responses;
Dataset for combining choice sets and responses data into a single
dataset; Modeling analysis for fitting conditional, random parameters, and
latent class logit models to the dataset; and Counting analysis for
calculating, summarizing, and visualizing BWS1 scores. For details on BWS1
in R, refer to Aizaki and Fogarty (2023) <doi:10.1016/j.jocm.2022.100394>.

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
