%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  SICoxCURE
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Single-Index/Cox Mixture Cure Model

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildArch:        noarch
BuildRequires:    R-CRAN-nloptr 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
BuildRequires:    R-parallel 
Requires:         R-CRAN-nloptr 
Requires:         R-stats 
Requires:         R-utils 
Requires:         R-parallel 

%description
Implements the Single-Index/Cox (SIC) mixture cure model proposed by
Amico, Van Keilegom and Legrand (2019) <doi:10.1111/biom.12999>. The
population survival function is written as S(t|x,z) = 1 - p(x) + p(x) *
Su(t|z), where p(x) = g(gamma'x) is the incidence (probability of being
uncured) modeled via a single-index structure with unknown link function g
estimated nonparametrically using kernel smoothing (Nadaraya-Watson
leave-one-out estimator), and Su(t|z) is the latency (conditional survival
of the uncured subjects) modeled via a Cox proportional hazards model.
Estimation is performed by maximum likelihood using an
Expectation-Maximization (EM) algorithm. The bandwidth for the kernel
estimator is selected at each EM iteration by likelihood cross-validation.
The package includes functions for fitting the model, predicting incidence
and survival for new observations, computing bootstrap standard errors,
and graphical visualization of the estimated link function and latency
survival.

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
