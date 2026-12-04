%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  mini007
%global packver   0.6.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.6.0
Release:          1%{?dist}%{?buildtag}
Summary:          Lightweight Framework for Orchestrating Multi-Agent Large Language Models

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildArch:        noarch
BuildRequires:    R-CRAN-cli >= 3.6.5
BuildRequires:    R-CRAN-R6 >= 2.6.1
BuildRequires:    R-CRAN-mirai >= 2.4.0
BuildRequires:    R-CRAN-checkmate >= 2.3.1
BuildRequires:    R-CRAN-glue >= 1.8.0
BuildRequires:    R-CRAN-uuid >= 1.2.0
BuildRequires:    R-CRAN-rlang >= 1.1.6
BuildRequires:    R-CRAN-DiagrammeR >= 1.0.11
BuildRequires:    R-CRAN-coro >= 1.0.0
BuildRequires:    R-CRAN-ellmer >= 0.4.0
BuildRequires:    R-CRAN-jsonlite 
Requires:         R-CRAN-cli >= 3.6.5
Requires:         R-CRAN-R6 >= 2.6.1
Requires:         R-CRAN-mirai >= 2.4.0
Requires:         R-CRAN-checkmate >= 2.3.1
Requires:         R-CRAN-glue >= 1.8.0
Requires:         R-CRAN-uuid >= 1.2.0
Requires:         R-CRAN-rlang >= 1.1.6
Requires:         R-CRAN-DiagrammeR >= 1.0.11
Requires:         R-CRAN-coro >= 1.0.0
Requires:         R-CRAN-ellmer >= 0.4.0
Requires:         R-CRAN-jsonlite 

%description
Provides tools for creating agents with persistent state using R6 classes
<https://cran.r-project.org/package=R6> and the 'ellmer' package
<https://cran.r-project.org/package=ellmer>. Tracks prompts, messages, and
agent metadata for reproducible, multi-turn large language model sessions.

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
