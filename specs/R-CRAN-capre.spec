%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  capre
%global packver   0.3.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.3.0
Release:          1%{?dist}%{?buildtag}
Summary:          Causal Price-Elastic Recourse with Graph Gating

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildArch:        noarch
BuildRequires:    R-stats 
BuildRequires:    R-splines 
BuildRequires:    R-CRAN-jsonlite 
BuildRequires:    R-utils 
Requires:         R-stats 
Requires:         R-splines 
Requires:         R-CRAN-jsonlite 
Requires:         R-utils 

%description
Searches for counterfactual actions under directional workflow prices,
shared setup costs and causal graph constraints, building on Diverse
Counterfactual Explanations by Mothilal, Sharma and Tan (2020)
<doi:10.1145/3351095.3372850> and causal algorithmic recourse by Karimi,
Schoelkopf and Valera (2021) <doi:10.1145/3442188.3445899>. Propagates
interventions through additive ridge or natural spline structural
equations and scores candidate states with user-supplied risk functions or
a cross-validated ensemble following van der Laan, Polley and Hubbard
(2007) <doi:10.2202/1544-6115.1309>. Quantifies inter-learner disagreement
and local training overlap following King and Zeng (2006)
<doi:10.1093/pan/mpj004>.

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
