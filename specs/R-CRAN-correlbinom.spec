%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  correlbinom
%global packver   0.0.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.0.1
Release:          1%{?dist}%{?buildtag}
Summary:          Correlated Binomial Probabilities

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.2.3
Requires:         R-core >= 3.2.3
BuildArch:        noarch
BuildRequires:    R-CRAN-Rmpfr 
BuildRequires:    R-methods 
Requires:         R-CRAN-Rmpfr 
Requires:         R-methods 

%description
Calculates the probabilities of k successes given n trials of a binomial
random variable with non-negative correlation across trials. The function
takes as inputs the scalar values the level of correlation or association
between trials, the success probability, the number of trials, an optional
input specifying the number of bits of precision used in the calculation,
and an optional input specifying whether the calculation approach to be
used is from Witt (2014) <doi:10.1080/03610926.2012.725148> or from Kuk
(2004) <doi:10.1046/j.1467-9876.2003.05369.x>. The output is a
(trials+1)-dimensional vector containing the likelihoods of 0, 1, ...,
trials successes.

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
