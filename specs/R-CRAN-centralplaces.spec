%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  centralplaces
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Settlement Hierarchies from Service Inventories and Flows

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-graphics 
BuildRequires:    R-grDevices 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-graphics 
Requires:         R-grDevices 
Requires:         R-stats 
Requires:         R-utils 

%description
Settlements are ranked into service tiers from two kinds of evidence: the
inventory of central functions each settlement offers and the flows of
people who travel to it for services. The inventory side provides the
Guttman scalogram with the coefficients of reproducibility (Guttman (1944)
<doi:10.2307/2086306>) and scalability (Menzel (1953)
<doi:10.1086/266460>), centrality indices from location coefficients
(Davies (1967) <doi:10.1080/00420986720080041>), population thresholds of
functions (Berry and Garrison (1958) <doi:10.2307/142299>), estimated here
by logistic regression, and the classification of scores into levels by
the exact optimal partition of Fisher (1958)
<doi:10.1080/01621459.1958.10501479> or by head/tail breaks (Jiang (2013)
<doi:10.1080/00330124.2012.700499>). The flow side provides dominant flows
and nodal regions (Nystuen and Dacey (1961) <doi:10.1007/BF01969070>),
weighted degree (Opsahl et al. (2010) <doi:10.1016/j.socnet.2010.03.006>),
PageRank, hub and authority scores, the dominance index and entropy of a
flow system (Limtanakool et al. (2007) <doi:10.1080/00420980701518990>),
its functional polycentricity (Green (2007)
<doi:10.1080/00420980701518941>), sector providers, and an integrated
degree with the multiplex participation coefficient (Battiston et al.
(2014) <doi:10.1103/PhysRevE.89.032804>). Rank-size estimation with the
rank minus one half correction (Gabaix and Ibragimov (2011)
<doi:10.1198/jbes.2009.06157>), primacy indices, the nearest-neighbour
ratio of Clark and Evans (1954) <doi:10.2307/1931034>, Huff (1964)
<doi:10.2307/1249154> market areas, breaking points and the weighted kappa
agreement of two hierarchies are included as well. Functional regions are
delimited by Intramax hierarchical aggregation (Masser and Brown (1975)
<doi:10.1068/a070509>); production-, attraction- and doubly constrained
and unconstrained gravity models of the flows are fitted by Poisson
regression (Flowerdew and Aitkin (1982)
<doi:10.1111/j.1467-9787.1982.tb00744.x>) within the family of spatial
interaction models of Wilson (1971) <doi:10.1068/a030001>; accessibility
is measured by the two-step floating catchment area (2SFCA) method (Luo
and Wang (2003) <doi:10.1068/b29120>) with optional distance decay (Luo
and Qi (2009) <doi:10.1016/j.healthplace.2009.06.002>); the stability of
the integrated degree under uncertain flows and weights is assessed by
Monte Carlo simulation; and the upper tail of the size distribution by the
estimator of Hill (1975) <doi:10.1214/aos/1176343247> and by the power-law
fit of Clauset et al. (2009) <doi:10.1137/070710111>, with its start
chosen by the Kolmogorov-Smirnov distance and a bootstrap goodness-of-fit
test. Written in base R; plain data frames and 'sf' objects are accepted,
and a synthetic region with planted tiers serves the examples.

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
