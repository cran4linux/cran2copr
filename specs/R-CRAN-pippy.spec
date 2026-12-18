%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  pippy
%global packver   0.0.4
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.0.4
Release:          1%{?dist}%{?buildtag}
Summary:          Orchestrate Functional Workflows Across Scenarios

License:          GPL-2 | GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.5.0
Requires:         R-core >= 4.5.0
BuildRequires:    R-datasets 
BuildRequires:    R-CRAN-dplyr 
BuildRequires:    R-CRAN-globals 
BuildRequires:    R-CRAN-igraph 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-super 
BuildRequires:    R-tools 
BuildRequires:    R-utils 
Requires:         R-datasets 
Requires:         R-CRAN-dplyr 
Requires:         R-CRAN-globals 
Requires:         R-CRAN-igraph 
Requires:         R-stats 
Requires:         R-CRAN-super 
Requires:         R-tools 
Requires:         R-utils 

%description
Make it easy for users to adopt a functional approach to their analysis
across a variety of scenarios. Pipelines are defined using a reduced
subset of R and, when run, use an intelligent approach to work planning
and object caching. Whilst the goal is to be "good enough" for many pieces
of analysis, by encouraging a functional approach, it remains easy to move
to more advanced alternatives such as targets, Landau (2021)
<doi:10.32614/CRAN.package.targets>.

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
