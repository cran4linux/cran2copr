%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  resolveR
%global packver   1.4.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.4.1
Release:          1%{?dist}%{?buildtag}
Summary:          Predicting Sample Outcomes from Compositional Data

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildRequires:    R-CRAN-Rcpp >= 1.0.0
BuildRequires:    R-CRAN-jsonlite 
BuildRequires:    R-methods 
Requires:         R-CRAN-Rcpp >= 1.0.0
Requires:         R-CRAN-jsonlite 
Requires:         R-methods 

%description
Predict sample-level outcomes from compositional data (species lists, item
sets, or any variable-length categorical input) with a neural network
trained on a learned representation of each sample's composition. The
composition can be encoded by feature hashing following Weinberger et al.
(2009) <doi:10.1145/1553374.1553516>, by learned embeddings pooled over
the sample, or by a transformer encoder following Vaswani et al. (2017)
<doi:10.48550/arXiv.1706.03762>, and regression and classification targets
are fitted jointly with held-out evaluation, cross-validation and
calibration diagnostics. The model runs in the RESOLVE engine, written in
C++ on 'libtorch'. It is not compiled into this package:
resolve.install_backend() fetches a prebuilt build into the user data
directory on request, with optional graphics processing unit (GPU)
acceleration through 'CUDA'.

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
