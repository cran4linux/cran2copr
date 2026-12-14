%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  aeflab
%global packver   0.1.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.1
Release:          1%{?dist}%{?buildtag}
Summary:          Analytics for Satellite Embedding Fields

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-stats 
Requires:         R-stats 

%description
Analytics for annual satellite embedding fields such as the 'AlphaEarth
Foundations' product (Brown et al. 2025) <doi:10.48550/arXiv.2507.22291>,
written in base R: de-quantisation of the stored 8-bit values, principal
component analysis, example-based similarity search, automatic thresholds,
spherical k-means with model selection indices, few-label classifiers,
spatial block cross-validation, the area of applicability of Meyer and
Pebesma (2021) <doi:10.1111/2041-210X.13650>, change between years,
polygon embeddings and the design-based accuracy and area estimator of
Olofsson et al. (2014) <doi:10.1016/j.rse.2014.02.015>. Results are
checked against an independent 'Python' implementation, and seeded random
draws come from a port of the 'NumPy' 'PCG64' generator, so they match
'NumPy' for the same seed.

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
