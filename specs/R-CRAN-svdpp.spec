%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  svdpp
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          SVD++ and Asymmetric-SVD Recommender Models

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-Matrix 
BuildRequires:    R-methods 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-CRAN-Matrix 
Requires:         R-methods 
Requires:         R-stats 
Requires:         R-utils 

%description
Latent factor models for collaborative filtering from Koren (2008)
<doi:10.1145/1401890.1401944>. SVD++ extends matrix factorisation in the
style of the singular value decomposition (SVD) with implicit feedback;
Asymmetric-SVD represents users only through the items they rated and can
score new users without refitting; and the regularised baseline predictor
models user and item biases. The models are written in R without compiled
code. Each can be estimated by stochastic gradient descent, with the
implicit-feedback updates grouped per user so that an epoch costs time
linear in the number of ratings, or by full-batch optimisation with the
limited-memory Broyden-Fletcher-Goldfarb-Shanno method with box
constraints (L-BFGS-B), with gradients computed by sparse matrix algebra.
Includes rating prediction, top-N recommendation, simulated data, and a
helper to download the 'MovieLens' data sets.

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
