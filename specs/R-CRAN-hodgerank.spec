%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  hodgerank
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Consistency of Pairwise Comparisons by Combinatorial Hodge Theory

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-rlang >= 1.0.0
BuildRequires:    R-CRAN-generics 
BuildRequires:    R-graphics 
BuildRequires:    R-CRAN-Matrix 
BuildRequires:    R-parallel 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-tibble 
BuildRequires:    R-utils 
Requires:         R-CRAN-rlang >= 1.0.0
Requires:         R-CRAN-generics 
Requires:         R-graphics 
Requires:         R-CRAN-Matrix 
Requires:         R-parallel 
Requires:         R-stats 
Requires:         R-CRAN-tibble 
Requires:         R-utils 

%description
Ranks items from pairwise comparisons, such as A/B test tournaments,
paired choices or votes, by HodgeRank, i.e. weighted least squares on the
comparison graph (Jiang, Lim, Yao and Ye (2011)
<doi:10.1007/s10107-010-0419-x>). The weighted residual is split into a
local (curl) part on the triangles of the design and a global (harmonic)
part on its longer loops. The package estimates the cyclic share of the
evidence that no single ranking can represent, with a parametric bootstrap
reference and an interval by test inversion, tests and locates
inconsistent triads, standardizes flows for differences in audience
composition across comparisons, and evaluates how a fixed traffic budget
should be split over tests.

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
