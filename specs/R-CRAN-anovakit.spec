%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  anovakit
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          ANOVA Workflows with Assumption Checks and Effect Sizes

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-ggplot2 >= 3.4.0
BuildRequires:    R-CRAN-car 
BuildRequires:    R-CRAN-emmeans 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-CRAN-ggplot2 >= 3.4.0
Requires:         R-CRAN-car 
Requires:         R-CRAN-emmeans 
Requires:         R-stats 
Requires:         R-utils 

%description
Provides a consistent set of wrappers around the analysis of variance
(ANOVA) designs that applied work most often needs: Welch's analysis of
variance (Welch (1951) <doi:10.1093/biomet/38.3-4.330>), the
Kruskal-Wallis test with Dunn post-hoc comparisons (Dunn (1964)
<doi:10.1080/00401706.1964.10490181>), analysis of covariance, repeated
measures with the Greenhouse-Geisser (Greenhouse and Geisser (1959)
<doi:10.1007/BF02289823>) and Huynh-Feldt (Huynh and Feldt (1976)
<doi:10.3102/10769986001001069>) corrections, multivariate analysis of
variance and covariance with Mardia's normality tests (Mardia (1970)
<doi:10.1093/biomet/57.3.519>) and Box's M (Box (1949)
<doi:10.1093/biomet/36.3-4.317>), and analyses of deviance for binary,
count and other generalised linear model responses. Each function
validates its input, checks the assumptions that matter for the method it
implements, reports effect sizes (with confidence intervals for
standardised mean differences, odds ratios and rate ratios), computes
estimated marginal means and pairwise comparisons, and returns 'ggplot2'
objects rather than drawing them. All eight functions share one argument
convention and return one S3 class with print(), summary() and plot()
methods.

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
