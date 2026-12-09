%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  statim
%global packver   0.1.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.1
Release:          1%{?dist}%{?buildtag}
Summary:          A Declarative Interface for Statistical Inference

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-rlang >= 1.2.0
BuildRequires:    R-CRAN-vctrs >= 0.7.0
BuildRequires:    R-CRAN-S7 >= 0.2.2
BuildRequires:    R-CRAN-tabstats >= 0.2.0
BuildRequires:    R-CRAN-cli 
BuildRequires:    R-CRAN-tibble 
BuildRequires:    R-CRAN-tidyselect 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-pillar 
Requires:         R-CRAN-rlang >= 1.2.0
Requires:         R-CRAN-vctrs >= 0.7.0
Requires:         R-CRAN-S7 >= 0.2.2
Requires:         R-CRAN-tabstats >= 0.2.0
Requires:         R-CRAN-cli 
Requires:         R-CRAN-tibble 
Requires:         R-CRAN-tidyselect 
Requires:         R-stats 
Requires:         R-utils 
Requires:         R-CRAN-pillar 

%description
A declarative interface for statistical inference built on the S7 object
system. The layouts of the statistical inference are described using
expressive variable mappers, null hypotheses are stated as mathematical
expressions over population parameters, and estimation is deferred until
explicitly requested. Supports estimation method involving hypothesis
testing and model-based inference with an extensible variant system for
registering custom estimation methods.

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
