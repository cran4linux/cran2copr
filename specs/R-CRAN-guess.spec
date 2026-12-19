%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  guess
%global packver   0.9.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.9.0
Release:          1%{?dist}%{?buildtag}
Summary:          Adjust Estimates of Learning for Guessing

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.0.0
Requires:         R-core >= 4.0.0
BuildArch:        noarch
BuildRequires:    R-CRAN-withr >= 3.0.3
BuildRequires:    R-CRAN-Rsolnp >= 2.0.1
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-checkmate 
Requires:         R-CRAN-withr >= 3.0.3
Requires:         R-CRAN-Rsolnp >= 2.0.1
Requires:         R-CRAN-rlang 
Requires:         R-stats 
Requires:         R-CRAN-checkmate 

%description
Provides tools to adjust estimates of learning for guessing-related bias
in educational and survey research. Implements standard guessing
correction methods and latent class models that leverage informative
pre-post test transitions to account for guessing behavior. The package
helps researchers obtain more accurate estimates of actual learning when
respondents may guess on closed-ended knowledge items. For theoretical
background and empirical validation, see Cor and Sood (2016)
<doi:10.1093/pan/mpw010>.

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
