%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  InkAgro
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Automated Analysis of Agricultural Field Experiments in Spanish

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-ggplot2 >= 3.3.0
BuildRequires:    R-CRAN-agricolae 
BuildRequires:    R-CRAN-car 
BuildRequires:    R-CRAN-haven 
BuildRequires:    R-CRAN-readxl 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-stringdist 
BuildRequires:    R-tools 
BuildRequires:    R-utils 
Requires:         R-CRAN-ggplot2 >= 3.3.0
Requires:         R-CRAN-agricolae 
Requires:         R-CRAN-car 
Requires:         R-CRAN-haven 
Requires:         R-CRAN-readxl 
Requires:         R-stats 
Requires:         R-CRAN-stringdist 
Requires:         R-tools 
Requires:         R-utils 

%description
Analyses agricultural field experiments with a single call: reads the
data, verifies that its structure matches the declared experimental design
(completely randomised, randomised complete block, two-factor factorial
and split-plot designs), fits the analysis of variance, checks the model
assumptions, flags outliers without silently removing them, and compares
treatment means with the tests implemented in 'agricolae', using
least-squares means when plots are missing. It also tidies hand-made field
spreadsheets (title rows, summary rows, merged cells, blocks in columns)
and records every change. Results are reported in Spanish for students and
researchers without prior training in R.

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
