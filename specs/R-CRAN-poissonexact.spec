%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  poissonexact
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Exact Conditional Inference for Poisson Regression

License:          Apache License (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-stats 
Requires:         R-CRAN-rlang 
Requires:         R-stats 

%description
Compute exact conditional maximum likelihood estimates, exact p-values,
and exact confidence intervals for categorical effects in Poisson
regression models with an optional offset and stratification. Nuisance
parameters (stratum intercepts and other model effects not under test) are
eliminated by conditioning on their sufficient statistics rather than
relying on asymptotic approximations, which matters when case counts are
small or sparse and standard Wald/likelihood-ratio inference is
unreliable. Three algorithms are provided for different problem shapes: a
fast closed-form method for a single two-level effect with strata as the
only nuisance structure, following Guess, Lydick, Small and Miller (1987)
<doi:10.1093/oxfordjournals.aje.a114535> and Guess and Thomas (1990)
<doi:10.1097/00001648-199001000-00016>; a multivariate shift algorithm for
arbitrary categorical covariates and strata, generalizing Hirji, Mehta and
Patel (1987) <doi:10.2307/2289388> to bounded Poisson counts; and a
network algorithm offering more aggressive mid-computation pruning for
larger problems, generalizing Mehta, Patel and Senchaudhuri (1992)
<doi:10.1080/10618600.1992.10474574> to bounded Poisson counts.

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
