%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  sheepdog
%global packver   3.4.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          3.4.1
Release:          1%{?dist}%{?buildtag}
Summary:          Sample, Validate and Calibrate 'BirdNET' Detections

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.2
Requires:         R-core >= 4.2
BuildArch:        noarch
BuildRequires:    R-CRAN-dplyr >= 1.1.1
BuildRequires:    R-CRAN-purrr >= 1.0.0
BuildRequires:    R-CRAN-jsonlite 
BuildRequires:    R-CRAN-pROC 
BuildRequires:    R-CRAN-readr 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-stringr 
BuildRequires:    R-CRAN-tibble 
BuildRequires:    R-CRAN-tidyr 
BuildRequires:    R-tools 
BuildRequires:    R-CRAN-withr 
BuildRequires:    R-CRAN-zip 
Requires:         R-CRAN-dplyr >= 1.1.1
Requires:         R-CRAN-purrr >= 1.0.0
Requires:         R-CRAN-jsonlite 
Requires:         R-CRAN-pROC 
Requires:         R-CRAN-readr 
Requires:         R-stats 
Requires:         R-CRAN-stringr 
Requires:         R-CRAN-tibble 
Requires:         R-CRAN-tidyr 
Requires:         R-tools 
Requires:         R-CRAN-withr 
Requires:         R-CRAN-zip 

%description
Checks whether automated detections from 'BirdNET' custom classifiers in
passive acoustic monitoring are real. Builds clip sets for manual
validation (top-score, random-occasion or random-recording designs),
following the multiple-method and observation-confirmation designs for
false-positive occupancy models of Miller et al. (2011)
<doi:10.1890/10-1396.1> and Chambert et al. (2015)
<doi:10.1890/14-1507.1>, summarises the reviewed clips, converts
confidence scores into probabilities of true detection, as described by
Wood and Kahl (2024) <doi:10.1007/s10336-024-02144-5>, with hierarchical
logistic models, and turns calibrated detections into nightly detection
histories and effort-standardised community matrices.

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
