%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  aiEvalR
%global packver   0.2.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.0
Release:          1%{?dist}%{?buildtag}
Summary:          Statistical and Psychometric Evaluation of AI Systems

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-stats 
Requires:         R-utils 

%description
Evaluates artificial intelligence (AI) systems as measurement instruments
using psychometric methods. Provides multi-facet generalizability theory
(G-study and D-study) via 'lme4', reliability via the intraclass
correlation coefficient (ICC), calibration via the expected calibration
error (ECE) and Brier score, robustness stress testing, group disparity
diagnostics, and behavioral evaluation from rater-scored responses:
rubric-based fidelity summaries, paired comparisons of two AI
configurations on the same scenarios, paired-variant disparity tests for
prompts written in different forms, and rater agreement (Cohen's kappa,
weighted kappa, intraclass correlation). Intervals for behavioral measures
come from a bootstrap that resamples scenarios. A one-call workflow prints
results with plain-language interpretation for non-specialist readers.
Item-level differential item functioning (DIF) based on item response
theory (IRT) is delegated to the 'aiDIF' package. Methods follow Cronbach,
Gleser, Nanda and Rajaratnam (1972, <ISBN:9780471188506>) and Brennan
(2001) <doi:10.1007/978-1-4757-3456-0>.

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
