%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  monteriskr
%global packver   0.1.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.1
Release:          1%{?dist}%{?buildtag}
Summary:          Bayesian Demand Modeling and Monte Carlo Risk Analysis for Events

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildArch:        noarch
BuildRequires:    R-CRAN-brms 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-CRAN-brms 
Requires:         R-stats 
Requires:         R-utils 

%description
Supports event planning under uncertain demand. Past attendance is
modelled with a Bayesian negative binomial regression fitted with the
'brms' package, Bürkner (2017) <doi:10.18637/jss.v080.i01>. Events that
sold out are treated as right-censored at venue capacity, so capped
attendance is not mistaken for true demand. Draws from the posterior
predictive distribution drive a Monte Carlo simulation of demand,
attendance (capped at capacity), revenue and profit for a planned set of
events, given ticket price, variable cost and fixed cost. Risk is
summarised by the mean, quantiles, probability of a loss, Value at Risk
and Conditional Value at Risk, Rockafellar and Uryasev (2000)
<doi:10.21314/JOR.2000.038>, and alternative scenarios can be compared
side by side. Helpers check input data and generate synthetic example
events.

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
