%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  BFM
%global packver   3.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          3.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          Beta Factor Model

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildArch:        noarch
BuildRequires:    R-CRAN-MASS 
BuildRequires:    R-CRAN-psych 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-caret 
BuildRequires:    R-CRAN-matrixcalc 
BuildRequires:    R-CRAN-ggplot2 
BuildRequires:    R-CRAN-tidyr 
Requires:         R-CRAN-MASS 
Requires:         R-CRAN-psych 
Requires:         R-stats 
Requires:         R-CRAN-caret 
Requires:         R-CRAN-matrixcalc 
Requires:         R-CRAN-ggplot2 
Requires:         R-CRAN-tidyr 

%description
Provides tools for factor analysis in financial and econometric settings
under Beta factor models. It includes functions to simulate factor-model
data with Beta-distributed idiosyncratic components (e.g., standard Beta,
scaled Beta, and truncated Beta distributions) and to conduct model
diagnostic assessments such as likelihood ratio tests for factor number
selection and goodness-of-fit tests for Beta distribution assumptions.
Estimation routines encompass maximum likelihood estimation for
finite-dimensional Beta factor models, regularized Beta factor analysis
for high-dimensional datasets, and shrinkage-based estimation for robust
Beta factor loading recovery in noisy or incomplete data environments. The
package's methodological framework is detailed in Guo G. (2023)
<doi:10.1007/s00180-022-01270-z>.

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
