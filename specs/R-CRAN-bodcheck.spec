%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  bodcheck
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Checks Before Building Benefit-of-the-Doubt Composite Indicators

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-lpSolve 
BuildRequires:    R-stats 
Requires:         R-CRAN-lpSolve 
Requires:         R-stats 

%description
Runs nine checks on the data and the modelling choices behind a
Benefit-of-the-Doubt (BoD) composite indicator before it is built. The
checks cover: (1) the number of units against the number of indicators;
(2) dominance of single indicators; (3) the interaction between
normalisation and weight restrictions; (4) invalid values and indicator
direction; (5) the influence of frontier units; (6) missing values, with
composite bounds and a monotonicity check; (7) redundant or nearly
constant indicators; (8) group sizes for group frontiers; (9) sensitivity
to the restriction values. Each check reports a status (ok, warning or
problem) and what it found, with the numbers. Includes a BoD estimator
following Cherchye et al. (2007) <doi:10.1007/s11205-006-9029-7>, with an
optional contribution cap (Wong and Beasley, 1990,
<doi:10.1057/jors.1990.120>) and weight-ratio bound (Thompson et al.,
1990, <doi:10.1016/0304-4076(90)90049-Y>).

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
