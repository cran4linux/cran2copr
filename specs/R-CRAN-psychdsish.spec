%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  psychdsish
%global packver   0.2.3
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.3
Release:          1%{?dist}%{?buildtag}
Summary:          Keep Data, R Code, and Outputs Organized and Reproducible

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1
Requires:         R-core >= 4.1
BuildArch:        noarch
BuildRequires:    R-CRAN-cli 
BuildRequires:    R-CRAN-dplyr 
BuildRequires:    R-CRAN-fs 
BuildRequires:    R-CRAN-jsonlite 
BuildRequires:    R-CRAN-purrr 
BuildRequires:    R-CRAN-quarto 
BuildRequires:    R-CRAN-rmarkdown 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-stringr 
BuildRequires:    R-CRAN-styler 
BuildRequires:    R-CRAN-tibble 
BuildRequires:    R-utils 
Requires:         R-CRAN-cli 
Requires:         R-CRAN-dplyr 
Requires:         R-CRAN-fs 
Requires:         R-CRAN-jsonlite 
Requires:         R-CRAN-purrr 
Requires:         R-CRAN-quarto 
Requires:         R-CRAN-rmarkdown 
Requires:         R-stats 
Requires:         R-CRAN-stringr 
Requires:         R-CRAN-styler 
Requires:         R-CRAN-tibble 
Requires:         R-utils 

%description
Creates a standardised project skeleton for research projects in R that is
loosely inspired by the 'psych-DS' data standard
(<https://psych-ds.github.io/>) for psychological data, and checks whether
an existing project follows the same conventions. The layout is not fully
'psych-DS' compliant -- most notably the 'dataset_description.json'
metadata file is optional rather than required, and can be generated from
the 'codebook' files -- hence 'psych-DS-ish'. Single- and multi-study
projects are supported. Alongside the directory structure it generates
'Quarto' templates for processing and analysis code (including a
'codebook' for the processed data), a 'README', a licence, a citation
file, a '.gitignore' with sensible defaults, and a 'Quarto' project file
that renders the code in order. A 'validator' function reports whether a
project follows the conventions, including whether raw data have changed
since they were first committed to 'Git' and whether rendered reports are
up to date, and, where it does not, how to fix it. 'RStudio' users can
create projects from the New Project wizard and validate them from the
'Addins' menu. See 'Hussey' (2026) <doi:10.5281/zenodo.21441984> for the
archived software record.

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
