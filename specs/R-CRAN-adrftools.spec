%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  adrftools
%global packver   0.2.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.0
Release:          1%{?dist}%{?buildtag}
Summary:          Estimating, Visualizing, and Testing Average Dose-Response Functions

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-ggplot2 >= 4.0.3
BuildRequires:    R-CRAN-cli >= 3.6.5
BuildRequires:    R-CRAN-sandwich >= 3.1.2
BuildRequires:    R-CRAN-collapse >= 2.1.9
BuildRequires:    R-CRAN-insight >= 1.4.3
BuildRequires:    R-CRAN-rlang >= 1.3.0
BuildRequires:    R-CRAN-marginaleffects >= 1.0.0
BuildRequires:    R-CRAN-arg >= 0.2.1
BuildRequires:    R-parallel 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-CRAN-ggplot2 >= 4.0.3
Requires:         R-CRAN-cli >= 3.6.5
Requires:         R-CRAN-sandwich >= 3.1.2
Requires:         R-CRAN-collapse >= 2.1.9
Requires:         R-CRAN-insight >= 1.4.3
Requires:         R-CRAN-rlang >= 1.3.0
Requires:         R-CRAN-marginaleffects >= 1.0.0
Requires:         R-CRAN-arg >= 0.2.1
Requires:         R-parallel 
Requires:         R-stats 
Requires:         R-utils 

%description
Facilitates estimating, visualizing, and testing average dose-response
functions (ADRFs) and shift effects for characterizing the causal effect
of a continuous (i.e., non-discrete) treatment or exposure. Includes
support for frequentist and Bayesian regression models, analytical and
bootstrap inference, and characterization of subgroup effects.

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
