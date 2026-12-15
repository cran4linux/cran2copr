%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  RapidFuzz
%global packver   1.2.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.2.0
Release:          1%{?dist}%{?buildtag}
Summary:          String Similarity Computation Using 'RapidFuzz'

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildRequires:    R-CRAN-Rcpp >= 1.0.13
BuildRequires:    R-CRAN-cli 
Requires:         R-CRAN-Rcpp >= 1.0.13
Requires:         R-CRAN-cli 

%description
R bindings to 'rapidfuzz-cpp', the 'C++' string matching library of the
'RapidFuzz' project by Max Bachmann
<https://github.com/rapidfuzz/rapidfuzz-cpp>, whose headers are bundled
with the package. Provides a high-performance interface for calculating
string similarities and distances, giving 'R' users access to its
algorithms for fuzzy matching and text analysis. Supported metrics include
Levenshtein, Damerau-Levenshtein, Hamming, Jaro, Jaro-Winkler, Longest
Common Subsequence (LCS), Optimal String Alignment (OSA), Indel, Prefix,
and Postfix distances and similarities, as well as multiple fuzzy matching
ratios. This is an independent binding, not affiliated with or endorsed by
the 'RapidFuzz' project.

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
