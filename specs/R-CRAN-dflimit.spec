%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  dflimit
%global packver   0.6.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.6.0
Release:          1%{?dist}%{?buildtag}
Summary:          Exact Limiting Distribution of the Dickey-Fuller t-Ratio

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0

%description
The distribution function, density, quantiles and moments of the limits of
the Dickey-Fuller t-ratios and coefficient statistics, under the unit root
and under local alternatives, for any piecewise smooth deterministic
terms: none, an intercept, polynomial trends of any order, trigonometric
terms, and breaks in level and slope at known dates. The initial
observation may be zero, fixed or stationary, the statistic may be centred
at a local null value, and the data may be detrended by generalized least
squares (GLS) as in Elliott, Rothenberg and Stock (1996)
<doi:10.2307/2171846>. Also covered are a variance and a persistence of
the innovations that change over the sample, at known dates or along a
path estimated from the data; the covariate-augmented t-ratio of Hansen
(1995) <doi:10.1017/S0266466600009993>; the first seasonal t-ratio of
Hylleberg, Engle, Granger and Yoo (1990)
<doi:10.1016/0304-4076(90)90080-D>; the ADFmax statistic of Leybourne
(1995) <doi:10.1111/j.1468-0084.1995.tb00040.x>, the larger of the
t-ratios of the forward and the reverse regression; point-optimal
statistics, local power and the asymptotic power envelope; and the
probabilities of regions of the limit experiment. The values come from the
exact representations of Bao, Broda and Kan (2026)
<doi:10.2139/ssrn.7745921>, "Exact Limiting Distributions of Unit Root
t-Ratios", and, for the regressions without deterministic terms, with an
intercept, and with an intercept and a trend, of Bao, Broda and Kan (2026)
<doi:10.2139/ssrn.7725619>, "Low-Rank Representations of the Classical
Dickey-Fuller Limits, with an Extension to Predictive Regressions",
evaluated by a multithreaded engine written in 'C'.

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
