%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  StructureMC
%global packver   1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Structured Matrix Completion

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.1.0
Requires:         R-core >= 3.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-MASS 
BuildRequires:    R-CRAN-matrixcalc 
Requires:         R-CRAN-MASS 
Requires:         R-CRAN-matrixcalc 

%description
Provides an efficient method to recover the missing block of an
approximately low-rank matrix. Current literature on matrix completion
focuses primarily on independent sampling models under which the
individual observed entries are sampled independently. Motivated by
applications in genomic data integration, we propose a new framework of
structured matrix completion (SMC) to treat structured missingness by
design [Cai T, Cai TT, Zhang A (2016)
<doi:10.1080/01621459.2015.1021005>]. Specifically, our proposed method
aims at efficient matrix recovery when a subset of the rows and columns of
an approximately low-rank matrix are observed. The main function in our
package, smc.FUN(), is for recovery of the missing block A22 of an
approximately low-rank matrix A given the other blocks A11, A12, A21.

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
