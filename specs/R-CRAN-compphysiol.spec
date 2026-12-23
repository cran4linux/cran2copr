%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  compphysiol
%global packver   0.5.6
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.5.6
Release:          1%{?dist}%{?buildtag}
Summary:          Computational Physiology Toolbox

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-deSolve 
BuildRequires:    R-CRAN-expm 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-units 
Requires:         R-CRAN-deSolve 
Requires:         R-CRAN-expm 
Requires:         R-stats 
Requires:         R-CRAN-units 

%description
Tools for building, simulating and estimating compartmental,
physiologically based pharmacokinetic/pharmacodynamic (PBPK/PD) and
systems biology models. Models are assembled from explicit components
(compartments, molecules, transports, reactions, equations, observables,
parameters and dosing) through a pipe-friendly interface with first-class
physical units based on 'units'. Models are translated into ordinary
differential equations and simulated efficiently with 'deSolve' or
'rxode2'; parameters can be estimated by maximum likelihood or, through
'nlmixr2est', with nonlinear mixed-effects methods. The package aims to
provide a flexible, modular framework for model building, simulation and
estimation while keeping the interface simple and intuitive.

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
