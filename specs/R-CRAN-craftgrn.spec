%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  craftgrn
%global packver   0.2.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.0
Release:          1%{?dist}%{?buildtag}
Summary:          Predict Transcription Factor Binding Sites from Chromatin Data

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1
Requires:         R-core >= 4.1
BuildRequires:    R-CRAN-lightgbm >= 4.3.0
BuildRequires:    R-CRAN-digest >= 0.6.24
BuildRequires:    R-CRAN-jsonlite 
BuildRequires:    R-CRAN-Rcpp 
BuildRequires:    R-stats 
BuildRequires:    R-tools 
BuildRequires:    R-utils 
Requires:         R-CRAN-lightgbm >= 4.3.0
Requires:         R-CRAN-digest >= 0.6.24
Requires:         R-CRAN-jsonlite 
Requires:         R-CRAN-Rcpp 
Requires:         R-stats 
Requires:         R-tools 
Requires:         R-utils 

%description
Predicts transcription factor binding sites from ATAC-seq, DNase-seq and
H3K27ac peaks with pre-trained per-transcription-factor gradient boosting
models (CraftTFBS, module 1 of CraftGRN). All analyses start from one
metadata table with one row per file. Local models can be trained from
ChIP-seq, CUT&Tag or CUT&RUN peaks, blended with the pre-trained models
and evaluated with an openness-matched metric. Identical results to the
'craftgrn' Python package.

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
