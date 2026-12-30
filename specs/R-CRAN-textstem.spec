%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  textstem
%global packver   0.1.4
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.4
Release:          1%{?dist}%{?buildtag}
Summary:          Tools for Stemming and Lemmatizing Text

License:          GPL-2
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.3.0
Requires:         R-core >= 3.3.0
BuildArch:        noarch
BuildRequires:    R-CRAN-quanteda >= 0.99.12
BuildRequires:    R-CRAN-lexicon >= 0.4.1
BuildRequires:    R-CRAN-koRpus.lang.en 
BuildRequires:    R-CRAN-dplyr 
BuildRequires:    R-CRAN-hunspell 
BuildRequires:    R-CRAN-koRpus 
BuildRequires:    R-CRAN-SnowballC 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-stringi 
BuildRequires:    R-CRAN-textclean 
BuildRequires:    R-CRAN-textshape 
BuildRequires:    R-utils 
Requires:         R-CRAN-quanteda >= 0.99.12
Requires:         R-CRAN-lexicon >= 0.4.1
Requires:         R-CRAN-koRpus.lang.en 
Requires:         R-CRAN-dplyr 
Requires:         R-CRAN-hunspell 
Requires:         R-CRAN-koRpus 
Requires:         R-CRAN-SnowballC 
Requires:         R-stats 
Requires:         R-CRAN-stringi 
Requires:         R-CRAN-textclean 
Requires:         R-CRAN-textshape 
Requires:         R-utils 

%description
Tools that stem and lemmatize text.  Stemming is a process that removes
endings such as affixes.  Lemmatization is the process of grouping
inflected forms together as a single base form.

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
