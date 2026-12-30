%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  genmeananalysis
%global packver   1.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          Generation Mean Analysis in Plant Breeding

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5
Requires:         R-core >= 3.5
BuildArch:        noarch
BuildRequires:    R-CRAN-ggplot2 
BuildRequires:    R-stats 
BuildRequires:    R-grDevices 
Requires:         R-CRAN-ggplot2 
Requires:         R-stats 
Requires:         R-grDevices 

%description
Performs biometrical genetics analysis using Generation Mean Analysis
(GMA). Includes generation summary statistics, Mather's scaling tests (A,
B, C, D, D_F3), Cavalli's Joint Scaling Test via Weighted Least Squares
(WLS), 3-parameter, 5-parameter, and 6-parameter genetic model fit
estimations (m, d, h, i, j, l), observed vs. expected generation means
comparison, Chi-square goodness-of-fit testing, and high-quality
publication ready visualizer functions. For more details refer Singh
(1984) <doi:10.1038/hdy.1984.76> and Hayman (1958)
<doi:10.1038/hdy.1958.36>.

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
