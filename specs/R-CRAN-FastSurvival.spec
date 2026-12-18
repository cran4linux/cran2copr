%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  FastSurvival
%global packver   2.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          2.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Fast Survival Analysis and Simulation for Clinical Trials

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildRequires:    R-CRAN-mvtnorm >= 1.2.5
BuildRequires:    R-CRAN-dqrng >= 0.4.0
BuildRequires:    R-graphics 
BuildRequires:    R-grDevices 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-Rcpp 
Requires:         R-CRAN-mvtnorm >= 1.2.5
Requires:         R-CRAN-dqrng >= 0.4.0
Requires:         R-graphics 
Requires:         R-grDevices 
Requires:         R-stats 
Requires:         R-CRAN-Rcpp 

%description
Provides fast alternatives to standard survival analysis functions in the
'survival' package, together with tools for time-to-event trial simulation
and sequential analysis. The estimation and testing functions cover a
single-time-point Kaplan-Meier estimator (survfit_fast()), log-rank tests
including weighted and stratified variants (survdiff_fast()), the
two-group Cox proportional hazards model (coxph_fast()), restricted mean
survival time (rmst_fast()), window mean survival time (wmst_fast()),
milestone survival comparison (milestone_fast()), median survival time
(medsurv_fast()), the max-combo test (maxcombo_fast()), the robust
modestly-weighted log-rank test (rmw_fast()), the weighted Kaplan-Meier
(Pepe-Fleming) test (wkm_fast()), the average hazard with survival weight
(ahsw_fast()), and the Kalbfleisch-Prentice average hazard ratio
(ahr_fast()). Besides vectors, these functions accept a model formula with
a data frame, and their results can be returned as data frames. The
simulation layer generates individual patient data (simdata_fast()) with
exponential, piecewise exponential, Weibull, lognormal, log-logistic, or
user-supplied survival times, or with two correlated endpoints from an
illness-death model with treatment switching or a Gumbel copula, with
parameters given by helper functions from medians, survival probabilities,
correlations, and proportions of dropout (pfsos_fast(), pwexp_fast(),
mixexp_fast(), dropout_fast()), determines the calendar time of each
analysis from combined event and calendar-time rules (cutoff_fast()),
changes the simulated trials after an interim analysis by dropping or
adding arms, changing the sample size, or enriching subgroups
(adapt_fast()), performs interim or sequential analyses (analysis_fast()),
compares several experimental arms with a shared control
(pairwise_fast()), applies treatment switching at progression or after an
interim analysis (switch_fast()), and aggregates operating characteristics
(simsummary_fast()). Group sequential efficacy and futility bounds are
computed by alpha and beta spending (gsspend_fast(), gsbound_fast()), at
the planned or the observed information, also from trials simulated under
the null hypothesis (simbound_fast()), together with their stopping
probabilities (gsprob_fast()). The conditional power of every simulated
trial at an interim look (condpower_fast()) is computed under the current
trend, a hazard ratio, the null hypothesis, or the moments of the
statistics estimated from simulated trials (zmoments_fast()). A graphical
multiple testing procedure with group sequential tests and non-binding or
binding futility bounds (graph_fast(), graphtest_fast()) is applied to
every simulated trial, for several endpoints, arms, or populations, and
the inverse normal or Fisher combination test with closed testing
(combtest_fast()) to trials changed at interim looks. The number of
events, the follow-up, the sample size, or the accrual duration that gives
a target power is solved by simulation with common random numbers
(size_fast()), also with futility bounds by beta spending, together with
the calendar times at which numbers of events are reached
(eventtime_fast()). A visualization layer assembles design-stage scenarios
(gen_scenario_fast()), describes the states and transitions of the data
generation (statediagram_fast()), and builds analysis-stage Kaplan-Meier
curves (kmcurve_fast()), each with plot and print methods; the graphs of
the multiple testing procedures also have plot methods. All functions are
designed for repeated evaluation inside large simulation loops, such as
adaptive sample-size re-estimation, probability-of-success calculations,
and regional consistency evaluation in multi-regional trials. Core
computations are implemented in 'C++' via 'Rcpp' for maximum performance.
Methodological background is described in Collett (2023,
ISBN:9781032252858).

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
