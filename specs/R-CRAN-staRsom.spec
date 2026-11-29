%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  staRsom
%global packver   0.3.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.3.0
Release:          1%{?dist}%{?buildtag}
Summary:          Self-Organising Maps for EEMs from DOM

License:          AGPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.4.0
Requires:         R-core >= 4.4.0
BuildArch:        noarch
BuildRequires:    R-CRAN-kohonen >= 3.0.12
BuildRequires:    R-CRAN-staRdom >= 1.1.32
BuildRequires:    R-CRAN-cluster 
BuildRequires:    R-CRAN-dplyr 
BuildRequires:    R-CRAN-eemR 
BuildRequires:    R-CRAN-ggplot2 
BuildRequires:    R-parallel 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-CRAN-kohonen >= 3.0.12
Requires:         R-CRAN-staRdom >= 1.1.32
Requires:         R-CRAN-cluster 
Requires:         R-CRAN-dplyr 
Requires:         R-CRAN-eemR 
Requires:         R-CRAN-ggplot2 
Requires:         R-parallel 
Requires:         R-stats 
Requires:         R-utils 

%description
Self-organising maps (SOM, Kohonen 2013)
<doi:10.1016/j.neunet.2012.09.018> for excitation emission matrix (EEM)
data of dissolved organic matter (DOM) prepared with 'staRdom'. Samples
are arranged on a map, grouped by clustering the prototype EEMs and
fluorescence regions are derived from correlated component planes
following Ejarque-Gonzalez and Butturini (2014)
<doi:10.1371/journal.pone.0099618>. Results can be split into sample
groups for subsequent PARAFAC analyses.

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
