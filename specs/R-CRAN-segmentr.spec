%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  segmentr
%global packver   0.2.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.0
Release:          1%{?dist}%{?buildtag}
Summary:          Segment Data With Maximum Likelihood

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 2.10
Requires:         R-core >= 2.10
BuildRequires:    R-CRAN-Rcpp >= 0.12.16
BuildRequires:    R-CRAN-foreach 
BuildRequires:    R-CRAN-glue 
Requires:         R-CRAN-Rcpp >= 0.12.16
Requires:         R-CRAN-foreach 
Requires:         R-CRAN-glue 

%description
Given a likelihood provided by the user, this package applies it to a
given matrix dataset in order to find change points in the data that
maximize the sum of the likelihoods of all the segments. This package
provides a handful of algorithms with different time complexities and
assumption compromises so the user is able to choose the best one for the
problem at hand. The implementation of the segmentation algorithms in this
package are based on the paper by Bruno M. de Castro, Florencia Leonardi
(2018) <arXiv:1501.01756>. The Berlin weather sample dataset was provided
by Deutscher Wetterdienst <https://dwd.de/>. You can find all the
references in the Acknowledgments section of this package's repository via
the URL below.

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
