%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  multihazard
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Multi-Hazard Exposure, Vulnerability and Risk Indices

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-stats 
Requires:         R-stats 

%description
Combines several natural hazards over the same exposed assets, such as
buildings and their occupants, for spatial planning and disaster-risk
analysis. Converts return periods into annual probabilities, bounds the
probability that any of several hazards occurs and propagates triggering
between hazards through an interaction matrix (Kappes et al. (2012)
<doi:10.1007/s11069-012-0294-2>; Gill and Malamud (2014)
<doi:10.1002/2013RG000445>). Evaluates lognormal fragility functions and
damage-state probabilities (Porter et al. (2007) <doi:10.1193/1.2720892>),
fits them to observed failures by maximum likelihood (Baker (2015)
<doi:10.1193/021113EQS025M>), applies depth-damage functions (Huizinga et
al. (2017) <doi:10.2760/16510>; Merz et al. (2010)
<doi:10.5194/nhess-10-1697-2010>), and computes exposure tables, scenario
losses and expected annual losses from return-period scenarios (Ward et
al. (2011) <doi:10.5194/nhess-11-3181-2011>; Olsen et al. (2015)
<doi:10.3390/w7010255>). Simulates spatially correlated ground-motion
fields for the loss distribution of a scenario (Jayaram and Baker (2009)
<doi:10.1002/eqe.922>) and for the event loss table of a stochastic event
set, with its loss-exceedance curve, return-period losses and average
annual loss (Crowley and Bommer (2006) <doi:10.1007/s10518-006-9009-y>;
Grossi and Kunreuther (2005) <doi:10.1007/b100669>), estimates casualties
from building damage (Coburn and Spence (2002) <doi:10.1002/0470855185>)
or with the empirical fatality model of Jaiswal and Wald (2010)
<doi:10.1193/1.3480331>, compares the benefits and costs of mitigation,
also under uncertainty (Mechler (2016) <doi:10.1007/s11069-016-2170-y>),
and describes dependent hazards with a Gaussian copula (Nelsen (2006)
<doi:10.1007/0-387-28678-0>; Genz (1992)
<doi:10.1080/10618600.1992.10477010>). Builds social vulnerability indices
by additive aggregation or by principal components (Cutter et al. (2003)
<doi:10.1111/1540-6237.8402002>) and a geometric risk index after the
Index for Risk Management (INFORM; Marin-Ferrer et al. (2017)
<doi:10.2760/094023>), and measures the uncertainty and the variance-based
sensitivity of index ranks to normalisation, aggregation and weights
(Saisana et al. (2005) <doi:10.1111/j.1467-985X.2005.00350.x>; Saltelli et
al. (2010) <doi:10.1016/j.cpc.2009.09.018>), with a cheaper screening by
elementary effects (Morris (1991) <doi:10.1080/00401706.1991.10484804>;
Campolongo et al. (2007) <doi:10.1016/j.envsoft.2006.10.004>). The
parameter tables shipped with the package are illustrative, not published
values. Written in base R; hazard intensities are sampled at the assets
beforehand.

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
