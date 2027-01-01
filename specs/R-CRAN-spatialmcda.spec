%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  spatialmcda
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Spatial Multi-Criteria Decision Analysis Under Uncertainty

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-stats 
Requires:         R-stats 

%description
Carries spatial units such as grid cells, parcels or districts from
criterion weights to land suitability classes for site selection, and
measures how certain the class of each unit is. Weights come from pairwise
comparisons by the analytic hierarchy process, with the consistency ratio
and the geometric consistency index (Saaty (1977)
<doi:10.1016/0022-2496(77)90033-5>; Aguarón and Moreno-Jiménez (2003)
<doi:10.1016/S0377-2217(02)00255-2>), from the CRITIC (criteria importance
through intercriteria correlation) method of Diakoulaki et al. (1995)
<doi:10.1016/0305-0548(94)00059-H>, from the entropy method or from rank
orders (Barron and Barrett (1996) <doi:10.1287/mnsc.42.11.1515>). Criteria
are standardised by normalisation or piecewise-linear value functions,
masked by Boolean constraints and aggregated by weighted linear
combination, ordered weighted averaging (Yager (1988)
<doi:10.1109/21.87068>), TOPSIS (technique for order of preference by
similarity to ideal solution; Hwang and Yoon (1981)
<doi:10.1007/978-3-642-48318-9>, who also describe the entropy weights),
VIKOR (multi-criteria optimisation and compromise solution, from the
Serbian VIseKriterijumska Optimizacija I Kompromisno Resenje; Opricovic
and Tzeng (2004) <doi:10.1016/S0377-2217(03)00020-1>) or PROMETHEE II
(preference ranking organisation method for enrichment evaluations; Brans
and Vincke (1985) <doi:10.1287/mnsc.31.6.647>). Scores are cut into
ordered classes by quantile, equal-interval, Fisher's optimal or fixed
breaks. Monte Carlo weight samples (Dirichlet, uniform on the simplex,
bounded, or perturbed pairwise judgements), optionally with criterion
values drawn with measurement errors, give per-unit class probabilities,
class confidence, rank acceptability indices and confidence factors
(Lahdelma et al. (1998) <doi:10.1016/S0377-2217(97)00163-X>) and the
holistic acceptability of SMAA-2, stochastic multicriteria acceptability
analysis (Lahdelma and Salminen (2001) <doi:10.1287/opre.49.3.444.11220>).
The sensitivity of every unit to the weights is measured by first-order
and total Sobol indices of the independent gamma factors behind the
Dirichlet weights (Saltelli et al. (2010) <doi:10.1016/j.cpc.2009.09.018>;
Jansen (1999) <doi:10.1016/S0010-4655(98)00154-4>), by Morris elementary
effects (Morris (1991) <doi:10.1080/00401706.1991.10484804>; Campolongo et
al. (2007) <doi:10.1016/j.envsoft.2006.10.004>) and by one-at-a-time
weight changes (Chen et al. (2010) <doi:10.1016/j.envsoft.2010.06.001>).
Moran's I with a permutation test (Moran (1950) <doi:10.2307/2332142>) and
local indicators of spatial association (Anselin (1995)
<doi:10.1111/j.1538-4632.1995.tb00338.x>) tell whether and where the
uncertain units cluster in space. Written in base R; 'sf' objects are
accepted and the results can be bound back to them, and 'terra' rasters
can be turned into units and back.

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
