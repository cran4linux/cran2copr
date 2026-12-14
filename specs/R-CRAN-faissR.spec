%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  faissR
%global packver   0.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1
Release:          1%{?dist}%{?buildtag}
Summary:          Nearest Neighbours, Prediction, and Clustering with 'FAISS'

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.6.0
Requires:         R-core >= 4.6.0
BuildRequires:    R-CRAN-Rcpp >= 1.1.0
BuildRequires:    R-CRAN-gpuinfo >= 0.2.0
BuildRequires:    R-CRAN-float 
BuildRequires:    R-methods 
Requires:         R-CRAN-Rcpp >= 1.1.0
Requires:         R-CRAN-gpuinfo >= 0.2.0
Requires:         R-CRAN-float 
Requires:         R-methods 

%description
Provides exact and approximate nearest-neighbour search, k-nearest
neighbour prediction, and k-means clustering for dense data. Uses the
Facebook AI Similarity Search ('FAISS') C++ library for CPU indexes, with
optional 'NVIDIA CUDA' and 'RAPIDS cuVS' providers for GPU execution.
Supports Euclidean, cosine, and correlation distances, reusable fitted
indexes, and single-precision input and output. Classification models
return predicted labels and class probabilities; regression models return
predicted responses. Uses a compatible installed 'FAISS' library or builds
the included CPU source. CPU builds do not require GPU libraries.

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
