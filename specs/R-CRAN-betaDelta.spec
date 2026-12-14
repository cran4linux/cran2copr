%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  betaDelta
%global packver   1.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Confidence Intervals for Standardized Regression Coefficients

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildArch:        noarch
BuildRequires:    R-CRAN-numDeriv 
Requires:         R-CRAN-numDeriv 

%description
Generates confidence intervals for standardized regression coefficients
using delta method standard errors for models fitted by lm() as described
in Yuan and Chan (2011) <doi:10.1007/s11336-011-9224-6> and Jones and
Waller (2015) <doi:10.1007/s11336-013-9380-y>. The package can also be
used to generate confidence intervals for R-squared, adjusted R-squared,
differences of standardized regression coefficients, semipartial
correlations, squared partial correlations, the improvement in R-squared,
and Cohen's f-squared, and as a general approach to performing the delta
method. A description of the package and code examples are presented in
Pesigan, Sun, and Cheung (2023) <doi:10.1080/00273171.2023.2201277>.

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
