%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  LogisNormIntegral
%global packver   0.2.10
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.10
Release:          1%{?dist}%{?buildtag}
Summary:          Certified Minimax Approximation of the Logistic-Normal Integral

License:          AGPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildArch:        noarch
BuildRequires:    R-stats 
Requires:         R-stats 

%description
Evaluate the logistic-normal integral, the expectation of a logistic
sigmoid under a Gaussian argument, via certified K-term minimax
normal-scale mixture approximations for K = 1, ..., 11, relaxed
Bernstein-Akhiezer certificates at K = 14 to 17, and a certified signed K
= 22 frontier (Delta = 3.6e-15), with error guaranteed below a certified
bound Delta_K*. The normal-scale-mixture approximation follows Monahan and
Stefanski (1992, ISBN:9780824785871), resting on the exact scale-mixture
representation of the logistic distribution given by Andrews and Mallows
(1974) <doi:10.1111/j.2517-6161.1974.tb00989.x> and Stefanski (1991)
<doi:10.1016/0167-7152(91)90181-P>. Weights and scales for K = 1, ..., 11
are the certified global minimax, with equioscillation and global
uniqueness proved via varisolvency, as set out in Li (2026)
<doi:10.48550/arXiv.2611.32270> and the package vignette. Also provides
asymptotic series, from the duality with the Mordell integrals of Zwegers
(2002) <doi:10.48550/arXiv.0807.4834>, for analytical work in small- and
large-variance regimes.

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
