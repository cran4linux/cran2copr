%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  SIEVEseq
%global packver   0.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          Unified Differential Expression, Variability and Skewness Analysis for RNA-Seq Data

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1
Requires:         R-core >= 4.1
BuildArch:        noarch
BuildRequires:    R-CRAN-sn 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-ggplot2 
Requires:         R-CRAN-sn 
Requires:         R-stats 
Requires:         R-CRAN-ggplot2 

%description
Provides a unified framework for the simultaneous testing of differential
expression, variability, and skewness of genes using RNA-Seq data. The
framework adopts a compositional data analysis approach for modelling
RNA-Seq count data, applies the centered log-ratio transformation to
obtain continuous variables, and uses the skew-normal distribution for
statistical inference. Methods are described in Li and Khang (bioRxiv
preprint, 2024, version 3) <doi:10.1101/2024.04.09.588804>.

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
