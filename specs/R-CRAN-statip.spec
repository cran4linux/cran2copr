%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  statip
%global packver   0.2.3
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.3
Release:          1%{?dist}%{?buildtag}
Summary:          Statistical Functions for Probability Distributions and Regression

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.1.3
Requires:         R-core >= 3.1.3
BuildRequires:    R-CRAN-clue 
BuildRequires:    R-graphics 
BuildRequires:    R-CRAN-rpart 
BuildRequires:    R-stats 
Requires:         R-CRAN-clue 
Requires:         R-graphics 
Requires:         R-CRAN-rpart 
Requires:         R-stats 

%description
A collection of miscellaneous statistical functions for probability
distributions: 'dbern()', 'pbern()', 'qbern()', 'rbern()' for the
Bernoulli distribution, and 'distr2name()', 'name2distr()' for
distribution names; probability density estimation: 'densityfun()'; most
frequent value estimation: 'mfv()', 'mfv1()'; other statistical measures
of location: 'cv()' (coefficient of variation), 'midhinge()',
'midrange()', 'trimean()'; construction of histograms: 'histo()',
'find_breaks()'; calculation of the Hellinger distance: 'hellinger()'; use
of classical kernels: 'kernelfun()', 'kernel_properties()'; univariate
piecewise-constant regression: 'picor()'.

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
