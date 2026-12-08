%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  BsplineQuantReg
%global packver   0.2.7
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.7
Release:          1%{?dist}%{?buildtag}
Summary:          Constrained Quantile Regression with B-Splines

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.3.0
Requires:         R-core >= 4.3.0
BuildArch:        noarch
BuildRequires:    R-CRAN-CVXR 
BuildRequires:    R-CRAN-ECOSolveR 
Requires:         R-CRAN-CVXR 
Requires:         R-CRAN-ECOSolveR 

%description
Quantile regression with B-splines under shape constraints. The package
handles splines of degrees 1 through 4 with monotonicity and convexity
constraints, as well as all degrees without constraints. The monotonicity
constraints for splines of degrees 3 to 4 (and convexity of degree 4 and
5) use the Karlin-Studden SOCP characterisation to impose the sign of the
derivatives. The method for monotone and convex constraints of cubic
splines is described in Abbes (2025) <doi:10.5281/zenodo.17427913>. The
package provides an independent polynomial and B-spline library for
conversion between PP-form and B-spline representation, evaluation,
differentiation, callable and non-callable objects, and basis
visualisation. It also supports multiple knots to capture singularities.
The graphical interface 'BsplineQuantRegGui' provides point-and-click
access to the functions. An equivalent Python package is available at
<https://pypi.org/project/BsplineQuantRegpy/>.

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
