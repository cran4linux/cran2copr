%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  npistat
%global packver   0.2.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.0
Release:          1%{?dist}%{?buildtag}
Summary:          Nonparametric Predictive Inference for Censored and Bernoulli Data

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildRequires:    R-stats 
Requires:         R-stats 

%description
Lower and upper probabilities for future observations under Hill's
assumption A(n) (Hill 1968 <doi:10.1080/01621459.1968.11009286>),
expressed through M-functions. For data censored on the right, the left or
within intervals of arbitrary width, the package gives the M-functions of
a sharing assumption that reproduces the right-censored theory of Coolen
and Yan (2004) <doi:10.1016/j.jspi.2003.07.004> exactly, the estimator of
Turnbull (1976) <doi:10.1111/j.2517-6161.1976.tb01597.x>, and survival
bounds for the next observation that contain that estimator under every
censoring pattern. For Bernoulli data it gives bounds on the number of
events among several future observations (Coolen 1998
<doi:10.1016/S0167-7152(97)00081-3>), and the same bounds from censored
data by completions. The same C sources back the 'Python' package
'npistat'.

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
