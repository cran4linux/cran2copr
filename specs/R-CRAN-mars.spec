%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  mars
%global packver   0.6.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.6.1
Release:          1%{?dist}%{?buildtag}
Summary:          Meta Analysis and Research Synthesis

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.2
Requires:         R-core >= 4.2
BuildArch:        noarch
BuildRequires:    R-CRAN-Matrix 
BuildRequires:    R-CRAN-matrixcalc 
BuildRequires:    R-CRAN-future.apply 
Requires:         R-CRAN-Matrix 
Requires:         R-CRAN-matrixcalc 
Requires:         R-CRAN-future.apply 

%description
Tools for meta-analysis and research synthesis, including univariate,
multivariate, multilevel, and network meta-analysis. Supports effect-size
computation and transformation, construction of within-study sampling
variance-covariance matrices, meta-regression, and synthesis of dependent
and repeated effects. Additional methods include path and factor modeling
following correlation synthesis, penalized meta-regression, and
exploratory random-forest meta-analysis. Provides model diagnostics,
robust inference, publication-bias assessment and adjustment, resampling
and sensitivity analyses, and graphics and reporting tools for evidence
synthesis. For background, see Cooper, Hedges, and Valentine (2019)
<doi:10.7758/9781610448864> and Schmid, Stijnen, and White (2020)
<doi:10.1201/9781315119403>.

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
