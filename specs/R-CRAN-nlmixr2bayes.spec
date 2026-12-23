%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  nlmixr2bayes
%global packver   0.0.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.0.1
Release:          1%{?dist}%{?buildtag}
Summary:          Bayesian Interface for 'nlmixr2'

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.2
Requires:         R-core >= 4.2
BuildRequires:    R-CRAN-nlmixr2est >= 7.0.3
BuildRequires:    R-CRAN-rxode2 >= 5.1.3
BuildRequires:    R-CRAN-rstan >= 2.26
BuildRequires:    R-CRAN-lotri >= 1.0.4
BuildRequires:    R-CRAN-checkmate 
BuildRequires:    R-CRAN-cli 
BuildRequires:    R-CRAN-digest 
BuildRequires:    R-methods 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-Rcpp 
BuildRequires:    R-CRAN-rstantools
Requires:         R-CRAN-nlmixr2est >= 7.0.3
Requires:         R-CRAN-rxode2 >= 5.1.3
Requires:         R-CRAN-rstan >= 2.26
Requires:         R-CRAN-lotri >= 1.0.4
Requires:         R-CRAN-checkmate 
Requires:         R-CRAN-cli 
Requires:         R-CRAN-digest 
Requires:         R-methods 
Requires:         R-stats 
Requires:         R-utils 
Requires:         R-CRAN-rstantools

%description
Bayesian estimation for 'nlmixr2' models by linking 'Stan' (via 'rstan')
directly to the compiled 'rxode2'/'nlmixr2est' likelihoods rather than
re-expressing the model in the 'Stan' language.  The ordinary differential
equation solving, residual-error models and censoring stay in one place
('rxode2'/'nlmixr2est'), and 'Stan' consumes the likelihood and its
analytically-supplied gradients as an external function.  Prior
distributions come from the model's ini({}) block, whose distribution
catalog is one-to-one with that of 'Stan'.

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
