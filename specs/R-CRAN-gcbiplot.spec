%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  gcbiplot
%global packver   0.3.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.3.0
Release:          1%{?dist}%{?buildtag}
Summary:          Gravity Canonical Biplot for Grouped Estimates Measured with Error

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-stats 
BuildRequires:    R-graphics 
BuildRequires:    R-grDevices 
BuildRequires:    R-utils 
Requires:         R-stats 
Requires:         R-graphics 
Requires:         R-grDevices 
Requires:         R-utils 

%description
Canonical (MANOVA) biplot whose individuals are estimated coefficient
vectors with known, heterogeneous and within-group correlated measurement
error, such as the exporter-specific coefficients of a structural gravity
model of trade (Gravity Canonical Biplot, GCB). A two-level model
separates true heterogeneity from estimation error; the package provides a
moment estimator of the heterogeneity matrix for components that are not
defined for every individual, precision-weighted group means with their
joint covariance, a null-hypothesis parametric bootstrap for the trace and
largest-root statistics, Holm-corrected pairwise Mahalanobis comparisons,
axis composition statistics, jackknife influence and confidence regions
for the group markers. Optional first-stage helpers estimate individual
gravity coefficients by Poisson pseudo-maximum likelihood with
high-dimensional fixed effects and their pairs-bootstrap covariance. The
biplot follows Gabriel (1971) <doi:10.1093/biomet/58.3.453> and the
estimator of the gravity model Santos Silva and Tenreyro (2006)
<doi:10.1162/rest.88.4.641>.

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
