%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  BKPTR
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Tests for Panel Threshold Regression Models

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5
Requires:         R-core >= 3.5
BuildArch:        noarch
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-sn 
Requires:         R-stats 
Requires:         R-CRAN-sn 

%description
Provides statistical tests for detecting threshold effects in short panel
data regression models. Under the null hypothesis, the model reduces to a
classical linear regression model, whereas under the alternative
hypothesis, it is a panel threshold regression (PTR) specification. The
testing procedures, including Gaussian, adaptive, and rank-based (van der
Waerden, Wilcoxon, Laplace, and data-driven scores) tests, are developed
within the local asymptotic normality (LAN) framework, as detailed in
Bourzik et al. (2025)
<https://revstat.ine.pt/index.php/REVSTAT/article/view/1014> and Bourzik
et al. (2026) <doi:10.19139/soic-2310-5070-3091>.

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
