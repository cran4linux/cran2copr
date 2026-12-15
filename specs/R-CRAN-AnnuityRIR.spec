%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  AnnuityRIR
%global packver   1.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Annuity Random Interest Rates

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildArch:        noarch
BuildRequires:    R-CRAN-EnvStats 
BuildRequires:    R-graphics 
BuildRequires:    R-grDevices 
BuildRequires:    R-CRAN-mc2d 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-tseries 
Requires:         R-CRAN-EnvStats 
Requires:         R-graphics 
Requires:         R-grDevices 
Requires:         R-CRAN-mc2d 
Requires:         R-stats 
Requires:         R-CRAN-tseries 

%description
Approximates the expected present value and the expected final value of a
unitary annuity-immediate or annuity-due when the interest rate is a
random variable, using the non-central moments of the capitalization
factor. Implemented approaches include empirical moments, fitted normal,
beta and triangular distributions, a tetraparametric arctangent function,
quadratic and cubic Taylor expansions, and the approximation of the
expectation of a ratio of random variables described by Mood, Graybill and
Boes (1974). Graphical tools compare the approximations, check the fitted
distributions and display bootstrap uncertainty. Methods are described in
Cruz Rambaud et al. (2015) <doi:10.23755/rm.v28i1.25>, Cruz Rambaud et al.
(2017) <doi:10.1007/978-3-319-54819-7_16> and Cruz Rambaud et al. (2023)
<doi:10.1007/s11135-020-01058-7>.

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
