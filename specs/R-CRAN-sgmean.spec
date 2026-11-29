%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  sgmean
%global packver   0.2.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.0
Release:          1%{?dist}%{?buildtag}
Summary:          Proportional Trimmed Mean

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildArch:        noarch
BuildRequires:    R-graphics 
BuildRequires:    R-stats 
Requires:         R-graphics 
Requires:         R-stats 

%description
Computes a proportional trimmed mean that resolves the integer truncation
problem of base R's mean(..., trim). When k = trim * n is non-integer, a
fractional discount (1 - delta) is applied to boundary observations, where
delta = k - floor(k). The resulting estimator is continuous in alpha for
any fixed n, syntactically identical to mean(..., trim), and compatible
with the 'Statgraphics' implementation. The package also provides standard
errors, confidence intervals and Yuen-type one-sample, paired and
two-sample t tests for trimmed means (following Yuen (1974)
<doi:10.1093/biomet/61.1.165>), a robust effect size, a truncation
diagnostic, and descriptive statistics (winsorized mean and sigma,
quantiles following Hyndman and Fan (1996)
<doi:10.1080/00031305.1996.10473566>, biweight scale, skewness, kurtosis).
See Gaviria Chaverra (2026) <doi:10.32614/CRAN.package.sgmean>.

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
