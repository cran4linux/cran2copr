%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  optimus
%global packver   0.2.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.0
Release:          1%{?dist}%{?buildtag}
Summary:          Model Based Diagnostics for Multivariate Cluster Analysis

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.1.0
Requires:         R-core >= 3.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-mvabund >= 3.1
BuildRequires:    R-CRAN-ordinal >= 2015.1.21
BuildRequires:    R-stats 
BuildRequires:    R-methods 
Requires:         R-CRAN-mvabund >= 3.1
Requires:         R-CRAN-ordinal >= 2015.1.21
Requires:         R-stats 
Requires:         R-methods 

%description
Assessment and diagnostics for comparing competing clustering solutions,
using predictive models. The main intended use is for comparing
clustering/classification solutions of ecological data (e.g.
presence/absence, counts, ordinal scores) to 1) find an optimal
partitioning solution, 2) identify characteristic species and 3) refine a
classification by merging clusters that increase predictive performance.
However, in a more general sense, this package can do the above for any
set of clustering solutions for i observations of j variables.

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
