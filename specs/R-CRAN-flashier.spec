%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  flashier
%global packver   1.0.63
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.0.63
Release:          1%{?dist}%{?buildtag}
Summary:          Empirical Bayes Matrix Factorization

License:          BSD_3_clause + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1
Requires:         R-core >= 4.1
BuildArch:        noarch
BuildRequires:    R-CRAN-ebnm >= 0.1.21
BuildRequires:    R-CRAN-Matrix 
BuildRequires:    R-parallel 
BuildRequires:    R-CRAN-dplyr 
BuildRequires:    R-CRAN-softImpute 
BuildRequires:    R-CRAN-irlba 
BuildRequires:    R-CRAN-ggplot2 
BuildRequires:    R-CRAN-ggrepel 
BuildRequires:    R-CRAN-fastTopics 
BuildRequires:    R-CRAN-cowplot 
BuildRequires:    R-CRAN-Polychrome 
BuildRequires:    R-CRAN-RColorBrewer 
BuildRequires:    R-CRAN-lifecycle 
BuildRequires:    R-CRAN-rlang 
Requires:         R-CRAN-ebnm >= 0.1.21
Requires:         R-CRAN-Matrix 
Requires:         R-parallel 
Requires:         R-CRAN-dplyr 
Requires:         R-CRAN-softImpute 
Requires:         R-CRAN-irlba 
Requires:         R-CRAN-ggplot2 
Requires:         R-CRAN-ggrepel 
Requires:         R-CRAN-fastTopics 
Requires:         R-CRAN-cowplot 
Requires:         R-CRAN-Polychrome 
Requires:         R-CRAN-RColorBrewer 
Requires:         R-CRAN-lifecycle 
Requires:         R-CRAN-rlang 

%description
Implements empirical Bayes matrix factorization (EBMF), a flexible
modeling framework for matrix factorization based on Wang and Stephens
(2021) <https://jmlr.org/papers/v22/20-589.html>. Includes many popular
matrix factorization methods such as SVD, sparse factor analysis (SFA),
non-negative matrix factorization (NMF) and semi-non-negative matrix
factorization (semi-NMF) as special cases. The model fitting algorithms
are implemented using a modular computational framework that efficiently
handles a variety of data types.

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
