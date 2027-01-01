%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  boundarygap
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Boundary Line Analysis for Yield Gap Studies

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.0.0
Requires:         R-core >= 4.0.0
BuildArch:        noarch
BuildRequires:    R-CRAN-ggplot2 >= 3.4.0
BuildRequires:    R-CRAN-quantreg 
BuildRequires:    R-splines 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
BuildRequires:    R-parallel 
BuildRequires:    R-grDevices 
BuildRequires:    R-tools 
Requires:         R-CRAN-ggplot2 >= 3.4.0
Requires:         R-CRAN-quantreg 
Requires:         R-splines 
Requires:         R-stats 
Requires:         R-utils 
Requires:         R-parallel 
Requires:         R-grDevices 
Requires:         R-tools 

%description
A complete, reproducible pipeline for boundary line analysis (BLA) of
field-survey yield data, following Webb (1972)
<doi:10.1080/00221589.1972.11514472>, Hajjarpoor et al. (2018)
<doi:10.1016/j.fcr.2018.06.003> and the review of Kamkar et al. (2025)
<doi:10.1016/j.agsy.2025.104392>: validation and preprocessing, outlier
flagging, predictor screening, binning, several boundary-point selection
strategies (bin maxima, bin quantiles, upper hull, moving-window maxima,
quantile regression and linear-programming envelopes), constrained
continuous piecewise-linear boundary functions (linear, two-segment and
three-segment forms), pipeline-level cross-validation and bootstrap
uncertainty, potential yield by Liebig's law of the minimum, explained and
unexplained yield gaps, attribution to limiting factors, and
publication-quality graphics.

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
