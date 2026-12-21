%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  CompositionalCRSE
%global packver   1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Cluster Robust Standard Errors for Compositional Data Regression Models

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.0
Requires:         R-core >= 4.0
BuildArch:        noarch
BuildRequires:    R-CRAN-Compositional 
BuildRequires:    R-CRAN-Compositionalcln 
BuildRequires:    R-CRAN-CompositionalSR 
BuildRequires:    R-CRAN-CompositionalZADR 
BuildRequires:    R-stats 
Requires:         R-CRAN-Compositional 
Requires:         R-CRAN-Compositionalcln 
Requires:         R-CRAN-CompositionalSR 
Requires:         R-CRAN-CompositionalZADR 
Requires:         R-stats 

%description
Functions to compute cluster robust standard errors (and covariance
matrices) of some regression models for compositional data with and
without zero values present. The cluster bootstrap follows Davison A.C.
and Hinkley D.V. (1997) <doi:10.1017/CBO9780511802843>, Field C.A. and
Welsh A.H. (2007) <doi:10.1111/j.1467-9868.2007.00593.x> and Cameron A.C.,
Gelbach J.B. and Miller D.L. (2008) <doi:10.1162/rest.90.3.414>. The
regression models covered are: the log-ratio regression of Aitchison J.
(1986, ISBN: 978-0-412-28060-3); the Kullback-Leibler divergence
regression of Murteira J.M.R. and Ramalho J.J.S. (2016)
<doi:10.1080/07474938.2013.806849> and Alenazi A.A. (2022)
<doi:10.18187/pjsor.v18i4.3969>; the Dirichlet regression of Maier M.J.
(2014) <https://epub.wu.ac.at/4077/>; the zero adjusted Dirichlet
regression of Tsagris M. and Stewart C. (2018)
<doi:10.1134/S1995080218030198>; and the conditional logistic normal
regression of Alzeley O. and Tsagris M. (2026)
<doi:10.48550/arXiv.2608.29954>.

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
