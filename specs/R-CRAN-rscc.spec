%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  rscc
%global packver   0.2.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.1
Release:          1%{?dist}%{?buildtag}
Summary:          R Source Code Similarity Evaluation by Variable/Function Names

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildArch:        noarch
BuildRequires:    R-CRAN-crayon 
BuildRequires:    R-CRAN-formatR 
BuildRequires:    R-CRAN-highlight 
BuildRequires:    R-CRAN-igraph 
BuildRequires:    R-CRAN-tm 
Requires:         R-CRAN-crayon 
Requires:         R-CRAN-formatR 
Requires:         R-CRAN-highlight 
Requires:         R-CRAN-igraph 
Requires:         R-CRAN-tm 

%description
Evaluates R source codes by variable and/or functions names. Similar
source codes should deliver similarity coefficients near one. Since
neither the frequency nor the order of the used names is considered, a
manual inspection of the R source code is required to check for
similarity. Possible use cases include detection of code clones for
improving software quality and of plagiarism amongst students'
assignments.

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
