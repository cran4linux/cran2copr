%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  ssadequacy
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Sample Size Adequacy: Joint Power, Precision, Stability and Feasibility Planning

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1
Requires:         R-core >= 4.1
BuildArch:        noarch
BuildRequires:    R-CRAN-lavaan >= 0.6.12
BuildRequires:    R-stats 
BuildRequires:    R-parallel 
Requires:         R-CRAN-lavaan >= 0.6.12
Requires:         R-stats 
Requires:         R-parallel 

%description
Implements the Sample Size Adequacy (SSA) framework, in which the minimum
adequate sample size is the smallest N that jointly satisfies
detectability (power), precision (confidence interval width, optionally
with assurance; Kelley and Rausch (2006)
<doi:10.1037/1082-989X.11.4.363>), stability (relative bias) and
feasibility (rate of admissible solutions). Provides closed-form
predictions of the binding criterion based on unit-information asymptotic
theory, generalizing Goodman and Berlin (1994)
<doi:10.7326/0003-4819-121-3-199408010-00008>, a calibrated
weak-identification law for the admissibility of confirmatory factor
analysis solutions, and Monte Carlo verification with root finding for
confirmatory factor analysis (via 'lavaan'), multiple regression and
one-way ANOVA. Non-normal data are generated with the method of Vale and
Maurelli (1983) <doi:10.1007/BF02293687>. An interactive 'shiny' planner
is included.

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
