%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  Rcausality
%global packver   0.0.12
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.0.12
Release:          1%{?dist}%{?buildtag}
Summary:          Causality Analysis for Time Series and Panel Data

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.0.0
Requires:         R-core >= 4.0.0
BuildRequires:    R-stats 
BuildRequires:    R-graphics 
BuildRequires:    R-grDevices 
BuildRequires:    R-parallel 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-Rcpp 
Requires:         R-stats 
Requires:         R-graphics 
Requires:         R-grDevices 
Requires:         R-parallel 
Requires:         R-utils 
Requires:         R-CRAN-Rcpp 

%description
A unified interface to causality detection methods for time series and
panel data, returning one result object with print, summary and plot
methods for two series, a data frame (all pairs), two blocks of series, a
panel of units observed over time, or the causal drivers of one explained
variable. The causality method, its Bayesian variant and the number of
processor cores are options of every call. Implements Granger causality
with classical and Bayesian decisions (spike-and-slab regression, the
hierarchical Minnesota prior for short series after Giannone, Lenza and
Primiceri (2015) <doi:10.1162/REST_a_00483>, and Bayes factors from the
Bayesian information criterion, the g-prior and the hyper-g prior); its
generalisations to integrated series (Toda and Yamamoto (1995)
<doi:10.1016/0304-4076(94)01616-8>), to nonlinear dependence (the
nonparametric test of Diks and Panchenko (2006)
<doi:10.1016/j.jedc.2005.08.008>, and a random-forest Granger-like test
with surrogate, out-of-sample and shadow-feature evidence) and to the
frequency domain (Breitung and Candelon (2006)
<doi:10.1016/j.jeconom.2005.02.004>); conditional mutual information with
local-permutation tests and the lag-shifted scheme of Zlatniczki et al.
(2021) <doi:10.3390/e23111450>; the Markov-chain approach of Stippinger et
al. (2023) <doi:10.3390/math11040852>; the degrees-of-freedom (conditional
variance) method of Telcs, Kurbucz and Jakovac (2025)
<doi:10.1103/PhysRevE.112.014204>; Bayesian dimensional causality of Benko
et al. (2024) <doi:10.1016/j.chaos.2024.115142>; the complexity-based
causal discovery of hidden common causes (CCDH) of Stippinger et al.
(2023) <doi:10.1016/j.chaos.2023.114054> and the degrees-of-freedom
entropy method of Jakovac et al.; the finite-resolution partial
information decomposition of Telcs (2026) <doi:10.3390/e28060641>; the
recurrence-plot criteria of Hirata and Aihara (2010)
<doi:10.1103/PhysRevE.81.016203> and the correlation-dimension relations
of Krakovska (2019) <doi:10.3390/e21090818>; transfer entropy and
convergent cross mapping as baselines; an optional wrapper, through the
'Python' package 'tigramite', for the causal discovery algorithm of Runge
et al. (2019) <doi:10.1126/sciadv.aau4996>, which combines the Peter-Clark
algorithm with momentary conditional independence tests (PCMCI). Every
method is available for panel data at the level of the units (with
false-discovery-rate control), of the group of units (Dumitrescu and
Hurlin (2012) <doi:10.1016/j.econmod.2012.02.014>, and combinations
calibrated by bootstrap or surrogates) and of the pooled units (the
half-panel-jackknife test of Juodis, Karavias and Sarafidis (2021)
<doi:10.1007/s00181-020-01970-9>, and pooled model-free statistics),
following the triangulation of Kosztyan, Matrai and Kiss (2026)
<doi:10.1111/twec.70148>. Further tools compare and benchmark methods, run
placebo, time-reversal and robustness analyses, produce causality-informed
forecasts with linear, Bayesian and random-forest models, and run on
several cores with results independent of the number of cores; every
method has a Bayesian variant with explicit priors and Bayes-factor or
posterior-probability decisions.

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
