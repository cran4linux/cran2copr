%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  CompositionalPDA
%global packver   1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Discriminant Analysis for Compositional Data Using Power Transformations

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.0
Requires:         R-core >= 4.0
BuildArch:        noarch
BuildRequires:    R-CRAN-Compositional 
BuildRequires:    R-graphics 
BuildRequires:    R-CRAN-mda 
BuildRequires:    R-parallel 
BuildRequires:    R-CRAN-rangen 
BuildRequires:    R-CRAN-Rfast 
BuildRequires:    R-stats 
Requires:         R-CRAN-Compositional 
Requires:         R-graphics 
Requires:         R-CRAN-mda 
Requires:         R-parallel 
Requires:         R-CRAN-rangen 
Requires:         R-CRAN-Rfast 
Requires:         R-stats 

%description
Regularied and flexible discriminant analysis, and naive Bayes classifiers
with compositional data using power--transformations. The relevant papers
are : Greenacre M. (2024) <doi:10.1007/s11634-024-00600-x>, Clarotto L.,
Allard D. and Menafoglio A. (2022) <doi:10.1016/j.spasta.2021.100570>,
Tsagris M., Preston S. and Wood A.T.A. (2016)
<doi:10.1007/s00357-016-9207-5>, Tsagris M.T., Preston S. and Wood A.T.A.
(2011) <doi:10.48550/arXiv.1106.1451>, Greenacre M. (2009)
<doi:10.1016/j.csda.2008.09.001>.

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
