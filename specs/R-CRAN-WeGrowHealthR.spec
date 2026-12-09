%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  WeGrowHealthR
%global packver   1.0.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.0.1
Release:          1%{?dist}%{?buildtag}
Summary:          Child Growth Data Analysis, Modelling and Reproducible Workflows

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-ggplot2 >= 3.4.0
BuildRequires:    R-CRAN-dplyr >= 1.1.0
BuildRequires:    R-CRAN-rlang >= 1.1.0
BuildRequires:    R-CRAN-cli 
BuildRequires:    R-grDevices 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-tibble 
BuildRequires:    R-utils 
BuildRequires:    R-splines 
BuildRequires:    R-tools 
BuildRequires:    R-parallel 
Requires:         R-CRAN-ggplot2 >= 3.4.0
Requires:         R-CRAN-dplyr >= 1.1.0
Requires:         R-CRAN-rlang >= 1.1.0
Requires:         R-CRAN-cli 
Requires:         R-grDevices 
Requires:         R-stats 
Requires:         R-CRAN-tibble 
Requires:         R-utils 
Requires:         R-splines 
Requires:         R-tools 
Requires:         R-parallel 

%description
Analyses longitudinal child growth data from data cleaning to publication
output, with one-call workflows for complete studies. The package covers
World Health Organization and US Centers for Disease Control and
Prevention z-scores, percentiles and nutritional status, prevalence and
trend analysis, mixed-model trajectories, SuperImposition by Translation
And Rotation (SITAR) growth curves and the pubertal spurt (Cole, Donaldson
and Ben-Shlomo (2010) <doi:10.1093/ije/dyq115>), quantile regression and
linear quantile mixed models for growth distributions (Geraci (2014)
<doi:10.18637/jss.v057.i13>), conditional growth references, functional
growth phenotypes, canalization and multistate models, prediction model
benchmarks with SHapley Additive exPlanations (SHAP), and a simulation
engine that produces teaching cohorts with known truth. Established
engines such as 'sitar', 'quantreg', 'lqmm', 'msm', 'fdapace' and 'mclust'
do the fitting, and the package adds growth-specific data handling,
cluster bootstraps, safeguards and reproducible parallel computing.
One-call workflows reproduce the analyses of a research program on the
growth of urban schoolchildren. The package accompanies the books Ho
(2027) "Child Growth Data Analysis and Modeling with R"
<https://nhanhocu.github.io/WeGrowHealthR/>, which is in preparation, and
its advanced companion.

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
