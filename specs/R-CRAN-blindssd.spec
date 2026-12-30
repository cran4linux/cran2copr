%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  blindssd
%global packver   0.2.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.0
Release:          1%{?dist}%{?buildtag}
Summary:          Bayesian Safety Signal Detection for Blinded Clinical Trial Data

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildRequires:    R-CRAN-ggplot2 >= 3.4.0
BuildRequires:    R-parallel 
BuildRequires:    R-CRAN-Rcpp 
BuildRequires:    R-stats 
Requires:         R-CRAN-ggplot2 >= 3.4.0
Requires:         R-parallel 
Requires:         R-CRAN-Rcpp 
Requires:         R-stats 

%description
Computes the posterior probability of a safety signal from blinded
clinical trial data with published Bayesian methods: the Poisson-based
model of Mukhopadhyay, Waterhouse and Hartford (2018)
<doi:10.1002/pst.1898> with the total exposure time or the total time at
risk, with the monitoring tools of Waterhouse et al. (2022)
<doi:10.1002/pst.2175>; the binomial model of Ball and Schnell (2016)
<doi:10.1007/978-3-319-42568-9_17>; the meta-analysis of several blinded
studies of Goren et al. (2020) <doi:10.1007/s43441-020-00183-7>; the
method of Gould and Wang (2017) <doi:10.1002/sim.7129>; the exponential
Bernoulli and log-logistic Bernoulli mixture models of Duncan (2026)
<doi:10.1080/10543406.2024.2395532>; the exposure-time Poisson model of
Schnell and Ball (2016) <doi:10.1177/2168479016656702>; the meta-analytic
predictive prior and mixture likelihood of Brock et al. (2023)
<doi:10.1002/pst.2278>; the Bayesian posterior probability threshold
method for the pooled event proportion or rate of Ball (2011)
<doi:10.1016/j.cct.2011.05.008> and Ye et al. (2020)
<doi:10.1007/s43441-020-00142-2>; and the control charts of the total
event count of Gould (2016) <doi:10.1002/sim.7073>. All posterior
quantities are obtained by numerical integration or in closed form instead
of Markov chain Monte Carlo sampling. Functions to simulate blinded trial
data, to estimate the operating characteristics of the models by
simulation, and to compute decision boundaries for event counts and their
exact operating characteristics, also for continuous monitoring, are
included.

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
