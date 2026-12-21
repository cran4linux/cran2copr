%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  PowerRanger
%global packver   0.1.2
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.2
Release:          1%{?dist}%{?buildtag}
Summary:          Randomization and Sample Size Calculation for Clinical Trials

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-dplyr 
BuildRequires:    R-CRAN-exact2x2 
BuildRequires:    R-CRAN-flextable 
BuildRequires:    R-CRAN-htmltools 
BuildRequires:    R-CRAN-labelled 
BuildRequires:    R-CRAN-officer 
BuildRequires:    R-CRAN-openxlsx 
BuildRequires:    R-CRAN-presize 
BuildRequires:    R-CRAN-purrr 
BuildRequires:    R-CRAN-rmarkdown 
BuildRequires:    R-CRAN-rpact 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-tidyr 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-WMWssp 
Requires:         R-CRAN-dplyr 
Requires:         R-CRAN-exact2x2 
Requires:         R-CRAN-flextable 
Requires:         R-CRAN-htmltools 
Requires:         R-CRAN-labelled 
Requires:         R-CRAN-officer 
Requires:         R-CRAN-openxlsx 
Requires:         R-CRAN-presize 
Requires:         R-CRAN-purrr 
Requires:         R-CRAN-rmarkdown 
Requires:         R-CRAN-rpact 
Requires:         R-stats 
Requires:         R-CRAN-tidyr 
Requires:         R-utils 
Requires:         R-CRAN-WMWssp 

%description
Provides tools for the design of clinical trials, including randomization
and treatment allocation list generation and sample size calculation.
Supports block randomization with or without stratification, with export
formats compatible with Ennov and REDCap. Sample size methods cover
superiority and non-inferiority trials with continuous or binary
endpoints, cluster randomized trials (including parallel, baseline-period,
and stepped-wedge designs), precision-based calculations, and phase II
designs based on Fleming's and A'Hern's methods. References: A'Hern (2001)
<doi:10.1002/sim.721>; Brown et al. (2001) <doi:10.1214/ss/1009213286>;
Donner and Klar (2000, ISBN:9780470711002); Eldridge et al. (2006)
<doi:10.1093/ije/dyl129>; Farrington and Manning (1990)
<doi:10.1002/sim.4780091208>; Fleming (1982) <doi:10.2307/2530297>; Fleiss
(1981, ISBN:9780471064282); Happ et al. (2019) <doi:10.1002/sim.7983>;
McNemar (1947) <doi:10.1007/BF02295996>; Teerenstra et al. (2012)
<doi:10.1002/sim.5352>; Wassmer and Brannath (2025,
ISBN:978-3-031-89668-2); Woertman et al. (2013)
<doi:10.1016/j.jclinepi.2013.01.009>.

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
