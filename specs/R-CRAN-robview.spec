%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  robview
%global packver   0.1.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.1
Release:          1%{?dist}%{?buildtag}
Summary:          Comprehensive Visualization of Risk-of-Bias Assessments

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-cli >= 3.6.0
BuildRequires:    R-CRAN-ggplot2 >= 3.4.0
BuildRequires:    R-CRAN-tidyr >= 1.3.0
BuildRequires:    R-CRAN-patchwork >= 1.2.0
BuildRequires:    R-CRAN-dplyr >= 1.1.0
BuildRequires:    R-stats 
BuildRequires:    R-tools 
BuildRequires:    R-utils 
Requires:         R-CRAN-cli >= 3.6.0
Requires:         R-CRAN-ggplot2 >= 3.4.0
Requires:         R-CRAN-tidyr >= 1.3.0
Requires:         R-CRAN-patchwork >= 1.2.0
Requires:         R-CRAN-dplyr >= 1.1.0
Requires:         R-stats 
Requires:         R-tools 
Requires:         R-utils 

%description
Produces publication-quality risk-of-bias visualization figures for a
comprehensive range of assessment tools used in systematic reviews and
evidence synthesis. Supported tools include the revised Cochrane
Risk-of-Bias tool for randomized trials (RoB 2), Risk Of Bias In
Non-randomized Studies of Interventions (ROBINS-I) and of Exposures
(ROBINS-E), Quality Assessment of Diagnostic Accuracy Studies (QUADAS-2)
and its comparative extension (QUADAS-C), Quality In Prognosis Studies
(QUIPS), Risk Of Bias In Systematic reviews (ROBIS), Prediction model Risk
Of Bias ASsessment Tool (PROBAST), the Newcastle-Ottawa Scale (NOS;
cohort, case-control, and cross-sectional variants), and Grading of
Recommendations, Assessment, Development and Evaluation (GRADE), plus a
flexible generic template. The package provides traffic-light plots,
weighted summary bar charts, Newcastle-Ottawa star plots, paired
forest-plus-risk-of-bias plots, interactive ('plotly') versions of the
figures, 'Word' and PDF report export, and a 'shiny' application for
point-and-click use. It builds on the design of the 'robvis' package
(McGuinness and Higgins, 2021 <doi:10.1002/jrsm.1411>), fixing a number of
its reported issues (including truncation beyond eight domains and
colour-aesthetic mismatch errors), and adds support for single-study
inputs, the 'Serious' judgement level, and the November 2024 revision of
the ROBINS-I domain order.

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
