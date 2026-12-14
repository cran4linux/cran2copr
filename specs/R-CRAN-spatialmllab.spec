%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  spatialmllab
%global packver   0.1.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.1
Release:          1%{?dist}%{?buildtag}
Summary:          Spatial Validation, Local Regression and Area of Applicability

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-stats 
BuildRequires:    R-tools 
BuildRequires:    R-utils 
Requires:         R-stats 
Requires:         R-tools 
Requires:         R-utils 

%description
Spatial validation, local regression and area of applicability for
predictive mapping, in base R. Validation designs for spatial prediction
(random k-fold, square and hexagonal blocks, coordinate clusters, buffered
leave-one-out and k-fold nearest-neighbour distance matching after
Linnenbrink et al. (2024) <doi:10.5194/gmd-17-5897-2024>),
nearest-neighbour distance diagnostics with the Wasserstein distance (Mila
et al. (2022) <doi:10.1111/2041-210X.13851>), empirical semivariograms
with Cressie weighted least squares fits, ordinary least squares,
geographically weighted regression and multiscale geographically weighted
regression (Fotheringham, Yang and Kang (2017)
<doi:10.1080/24694452.2017.1352480>), cross-validation metrics, Moran's I
of residuals, and the dissimilarity index and area of applicability of
Meyer and Pebesma (2021) <doi:10.1111/2041-210X.13650>. Reads a JSON run
manifest (schema 1) and its sample table; the results are checked against
reference values from an independent 'Python' implementation.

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
