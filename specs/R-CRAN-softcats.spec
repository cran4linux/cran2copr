%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  softcats
%global packver   1.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          Regression on Predicted Categories with Calibrated Probabilities

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-ranger >= 0.12.0
BuildRequires:    R-CRAN-generics >= 0.1.0
BuildRequires:    R-graphics 
BuildRequires:    R-stats 
Requires:         R-CRAN-ranger >= 0.12.0
Requires:         R-CRAN-generics >= 0.1.0
Requires:         R-graphics 
Requires:         R-stats 

%description
Estimates the association between an outcome and a latent categorical
group from calibrated class probabilities instead of predicted labels.
Assigning each observation its most likely category or thresholding the
probabilities distorts regression estimates (for a binary group it
typically attenuates them) and can give confidence intervals whose
coverage is far below the nominal level. The estimator partials the
controls out of the outcome and the probabilities with cross-fitted
machine learning nuisance functions and solves a Neyman-orthogonal moment
equation, with heteroskedasticity- or cluster-robust standard errors and
optional weights. Further functions report how much information the
probabilities carry beyond the controls, test conditional calibration and
direct effects of classifier features on labelled data, recalibrate the
probabilities on such data, bound the bias from calibration error, and
compare the estimate with hard-label regressions, including the distortion
and the implied coverage of the cross-fitted hard-label estimate. Methods
follow Kurbucz (2026) <doi:10.48550/arXiv.2608.11784> for several
categories and coarsening, Kurbucz (2026) <doi:10.48550/arXiv.2605.12780>
for confidence thresholding, and the cross-fitting of Chernozhukov et al.
(2018) <doi:10.1111/ectj.12097>.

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
