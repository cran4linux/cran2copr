%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  imisr
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Incremental Mixture Importance Sampling

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.0.0
Requires:         R-core >= 4.0.0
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
Draws samples from a posterior distribution and estimates the marginal
likelihood (model evidence) with incremental mixture importance sampling
(IMIS). Starting from a sample of the prior, the importance sampling
function is built up iteratively as a defensive mixture of the prior and
multivariate normal components centered where the current importance
weights are largest, optionally after an optimization stage that locates
local posterior modes (IMIS-opt). Designed for calibrating mechanistic and
simulation models, whose posteriors are often ridge-shaped or multimodal.
Computations are done on the log scale; several components can be added
per iteration; new draws can come from the newest components, as in
Raftery and Bao (2010) <doi:10.1111/j.1541-0420.2010.01399.x>, or from the
whole current mixture, as in Steele, Raftery and Emond (2006)
<doi:10.1198/106186006X132358>; and likelihood evaluations can run in
parallel with the 'future' package.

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
