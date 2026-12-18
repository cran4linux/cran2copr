%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  compute.es
%global packver   0.3-0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.3.0
Release:          1%{?dist}%{?buildtag}
Summary:          Compute Effect Sizes

License:          GPL-2
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildArch:        noarch

%description
Functions for calculating widely used effect sizes (ES), along with their
variances, confidence intervals, and p-values. Output includes Cohen's d
(mean difference), Hedges' g (unbiased estimate of d), r (correlation
coefficient), z' (Fisher's z), and OR (odds ratio and log odds ratio),
together with NNT (number needed to treat), U3, CLES (Common Language
Effect Size), and Cliff's Delta. Uses standard formulas from The Handbook
of Research Synthesis and Meta-Analysis (Cooper, Hedges, & Valentine,
2009), alongside a unified compute_es() entry point for mixed-study coding
sheets with method provenance, full-precision S3 output, paired designs,
regression coefficients, median and IQR or range conversions (Luo et al.,
2018; Wan et al., 2014), non-parametric tests, exact small-sample
confidence intervals, and to_escalc() for 'metafor' models. Companion web
calculators, interactive browser courses, and the point-and-click
'InPress' Quarto manuscript and meta-analysis studio are available at
<https://acdelre.com/apps/compute_es/> and
<https://acdelre.com/inpress.html>.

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
