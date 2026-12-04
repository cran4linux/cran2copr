%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  NetSimR
%global packver   0.4.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.4.0
Release:          1%{?dist}%{?buildtag}
Summary:          Non-Life Actuarial Pricing, Reserving, Reinsurance and Capital

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-shiny >= 1.8.1
BuildRequires:    R-CRAN-bslib >= 0.9.0
BuildRequires:    R-parallel 
BuildRequires:    R-methods 
BuildRequires:    R-splines 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
BuildRequires:    R-graphics 
BuildRequires:    R-grDevices 
Requires:         R-CRAN-shiny >= 1.8.1
Requires:         R-CRAN-bslib >= 0.9.0
Requires:         R-parallel 
Requires:         R-methods 
Requires:         R-splines 
Requires:         R-stats 
Requires:         R-utils 
Requires:         R-graphics 
Requires:         R-grDevices 

%description
Actuarial methods for pricing, reserving, reinsurance and capital in
non-life insurance, with six 'shiny' tools that run them without writing
code, and that also run in a web browser, without installing R, on the
package's website. Pricing: a Tweedie family for generalised linear models
of the loss cost, rate reviews with on-level premiums, the indicated rate
change and Buhlmann-Straub credibility, and the simulation of claims from
frequency and severity distributions with Pareto tails. Reserving: the
chain ladder with Mack's standard errors and tail factors, the
Bornhuetter-Ferguson, Benktander and Cape Cod methods, a bootstrap of the
reserves, the one-year view of Merz and Wuthrich, the Munich chain ladder
of paid and incurred claims, the growth curves of Clark (2003), a chain
ladder for claims inflation, and actual against expected development.
'IFRS' 17 and 'Solvency II': the discounting of reserves, the risk
adjustment, and the standard formula's non-life premium and reserve risk.
Reinsurance: excess of loss pricing with the burning cost, a Pareto model
of the large losses and exposure rating with the MBBEFD curves of
Bernegger (1997) <doi:10.2143/AST.27.1.563208> or a claim size
distribution, the technical premium with reinstatements, and the
comparison of reinsurance programmes by their cost and the capital they
save. Capital: portfolios of several lines joined by a Gaussian or t
copula, with value at risk, tail value at risk and capital allocation.
Severity: capped means, exposure curves and increased limit factors for
LogNormal, Gamma, Pareto, sliced LogNormal-Pareto and sliced Gamma-Pareto
distributions, the density, distribution and quantile functions of the
sliced distributions, and pure incurred but not reported (IBNR) exposure
from a LogNormal or Gamma reporting delay. The tools are a claims
simulator with reinsurance structures, and tools for fitting claim
frequency and severity distributions, fitting generalised linear models
with rate tables, claims reserving, reinsurance pricing and portfolio
capital; each writes a report. Methods used in the package refer to Free
for All by Yiannis Parizas (2023)
<https://www.theactuary.com/2023/03/02/free-all>; Escaping the triangle by
Yiannis Parizas (2019)
<https://www.theactuary.com/features/2019/06/2019/06/05/escaping-triangle>;
Taken to excess by Yiannis Parizas (2019)
<https://www.theactuary.com/features/2019/03/2019/03/06/taken-excess>.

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
