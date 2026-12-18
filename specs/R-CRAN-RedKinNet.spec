%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  RedKinNet
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Selection of Unrelated Individuals from Kinship Networks

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5
Requires:         R-core >= 3.5
BuildArch:        noarch
BuildRequires:    R-graphics 
BuildRequires:    R-grDevices 
BuildRequires:    R-CRAN-igraph 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-withr 
Requires:         R-graphics 
Requires:         R-grDevices 
Requires:         R-CRAN-igraph 
Requires:         R-stats 
Requires:         R-CRAN-withr 

%description
Selects sets of mutually unrelated individuals from pairwise kinship
estimates. Pairs related above a kinship threshold, such as the cutoffs of
Manichaikul et al. (2010) <doi:10.1093/bioinformatics/btq559>, form a
network whose connected components (families) are resolved as maximum
independent set problems, by an exact elimination algorithm that also
handles the large families of genetic isolates, or by structural rules. A
largest set of unrelated individuals can be drawn uniformly at random
among all such sets, with exact inclusion probabilities, chosen within
families by preferences for individuals, or chosen jointly across families
to approach a target proportion or mean of a covariate, optionally trading
selection size for composition. Samples are screened for duplicates and
possible contamination, and diagnostics document how each individual was
selected.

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
