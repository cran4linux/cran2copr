%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  gsubfn
%global packver   0.7
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.7
Release:          1%{?dist}%{?buildtag}
Summary:          Utilities for Strings and Function Arguments

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildArch:        noarch
BuildRequires:    R-CRAN-proto 
Requires:         R-CRAN-proto 

%description
The gsubfn function is like gsub but can take a replacement function or
certain other objects instead of the replacement string. Matches and back
references are input to the replacement function and replaced by the
function output.  gsubfn can be used to split strings based on content
rather than delimiters and for quasi-perl-style string interpolation. The
package also has facilities for translating formulas to functions and
allowing such formulas in function calls instead of functions.  This can
be used with R functions such as apply, sapply, lapply, optim, integrate,
xyplot, Filter and any other function that expects another function as an
input argument or functions like cat or sql calls that may involve strings
where substitution is desirable. There is also a facility for returning
multiple objects from functions and a version of transform that allows the
RHS to refer to LHS used in the same transform.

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
