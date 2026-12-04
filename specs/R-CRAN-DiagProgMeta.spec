%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  DiagProgMeta
%global packver   0.1.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.1
Release:          1%{?dist}%{?buildtag}
Summary:          Diagnostic and Prognostic Meta-Analysis with Sensitivity Analysis

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5
Requires:         R-core >= 3.5
BuildArch:        noarch
BuildRequires:    R-graphics 
BuildRequires:    R-grDevices 
BuildRequires:    R-CRAN-lifecycle 
BuildRequires:    R-CRAN-mixmeta 
BuildRequires:    R-CRAN-numDeriv 
BuildRequires:    R-parallel 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-graphics 
Requires:         R-grDevices 
Requires:         R-CRAN-lifecycle 
Requires:         R-CRAN-mixmeta 
Requires:         R-CRAN-numDeriv 
Requires:         R-parallel 
Requires:         R-stats 
Requires:         R-utils 

%description
Provides methods for meta-analysis of diagnostic test accuracy and
prognostic studies. The package estimates the summary receiver operating
characteristic (SROC) curve for diagnostic test accuracy and the
time-dependent SROC curve for prognostic studies. It also provides
likelihood-based sensitivity analyses to assess the potential impact of
publication bias on these curves. The methods are described in Hattori and
Zhou (2016) <doi:10.1002/sim.7029>, Reitsma et al. (2005)
<doi:10.1016/j.jclinepi.2005.02.022>, Zhou et al. (2023)
<doi:10.1002/sim.9643>, and Zhou et al. (2025) <doi:10.1017/rsm.2025.14>.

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
