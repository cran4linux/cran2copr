%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  apa7
%global packver   0.4.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.4.0
Release:          1%{?dist}%{?buildtag}
Summary:          Writing Documents in American Psychological Association Style, Seventh Edition

License:          CC0
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-tidyselect >= 1.2.0
BuildRequires:    R-CRAN-bayestestR 
BuildRequires:    R-CRAN-cli 
BuildRequires:    R-CRAN-correlation 
BuildRequires:    R-CRAN-dplyr 
BuildRequires:    R-CRAN-effectsize 
BuildRequires:    R-CRAN-flextable 
BuildRequires:    R-CRAN-ftExtra 
BuildRequires:    R-CRAN-glue 
BuildRequires:    R-CRAN-insight 
BuildRequires:    R-CRAN-knitr 
BuildRequires:    R-CRAN-parameters 
BuildRequires:    R-CRAN-performance 
BuildRequires:    R-CRAN-psych 
BuildRequires:    R-CRAN-purrr 
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-CRAN-S7 
BuildRequires:    R-CRAN-scales 
BuildRequires:    R-CRAN-shiny 
BuildRequires:    R-CRAN-signs 
BuildRequires:    R-CRAN-stringr 
BuildRequires:    R-CRAN-systemfonts 
BuildRequires:    R-CRAN-tibble 
BuildRequires:    R-CRAN-tidyr 
Requires:         R-CRAN-tidyselect >= 1.2.0
Requires:         R-CRAN-bayestestR 
Requires:         R-CRAN-cli 
Requires:         R-CRAN-correlation 
Requires:         R-CRAN-dplyr 
Requires:         R-CRAN-effectsize 
Requires:         R-CRAN-flextable 
Requires:         R-CRAN-ftExtra 
Requires:         R-CRAN-glue 
Requires:         R-CRAN-insight 
Requires:         R-CRAN-knitr 
Requires:         R-CRAN-parameters 
Requires:         R-CRAN-performance 
Requires:         R-CRAN-psych 
Requires:         R-CRAN-purrr 
Requires:         R-CRAN-rlang 
Requires:         R-CRAN-S7 
Requires:         R-CRAN-scales 
Requires:         R-CRAN-shiny 
Requires:         R-CRAN-signs 
Requires:         R-CRAN-stringr 
Requires:         R-CRAN-systemfonts 
Requires:         R-CRAN-tibble 
Requires:         R-CRAN-tidyr 

%description
Create tables and format statistics in the style of the Publication Manual
of the American Psychological Association, Seventh Edition. Functions turn
fitted models and data into APA-style tables (regression, mixed,
multinomial, count, and generalized additive models; ANOVA; hypothesis
tests; descriptive statistics; correlations; reliability; factor analysis;
structural equation models; estimated marginal means; and meta-analyses),
write their table notes, and extend 'flextable' for tables made by hand.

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
