%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  flexCountReg
%global packver   1.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          Estimation of a Variety of Count Regression Models

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.5.0
Requires:         R-core >= 4.5.0
BuildRequires:    R-CRAN-Rcpp >= 1.0.12
BuildRequires:    R-CRAN-cureplots 
BuildRequires:    R-CRAN-generics 
BuildRequires:    R-graphics 
BuildRequires:    R-grDevices 
BuildRequires:    R-CRAN-gsl 
BuildRequires:    R-CRAN-gt 
BuildRequires:    R-CRAN-knitr 
BuildRequires:    R-CRAN-MASS 
BuildRequires:    R-CRAN-Matrix 
BuildRequires:    R-CRAN-maxLik 
BuildRequires:    R-methods 
BuildRequires:    R-CRAN-nlme 
BuildRequires:    R-CRAN-randtoolbox 
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-CRAN-sandwich 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-tibble 
BuildRequires:    R-tools 
BuildRequires:    R-CRAN-truncnorm 
BuildRequires:    R-utils 
Requires:         R-CRAN-Rcpp >= 1.0.12
Requires:         R-CRAN-cureplots 
Requires:         R-CRAN-generics 
Requires:         R-graphics 
Requires:         R-grDevices 
Requires:         R-CRAN-gsl 
Requires:         R-CRAN-gt 
Requires:         R-CRAN-knitr 
Requires:         R-CRAN-MASS 
Requires:         R-CRAN-Matrix 
Requires:         R-CRAN-maxLik 
Requires:         R-methods 
Requires:         R-CRAN-nlme 
Requires:         R-CRAN-randtoolbox 
Requires:         R-CRAN-rlang 
Requires:         R-CRAN-sandwich 
Requires:         R-stats 
Requires:         R-CRAN-tibble 
Requires:         R-tools 
Requires:         R-CRAN-truncnorm 
Requires:         R-utils 

%description
Maximum likelihood and maximum simulated likelihood estimation of
regression models for count data with flexible distributions. Twenty-eight
count families are available, including the negative binomial (NB-1, NB-2,
NB-P), generalized Poisson, Conway-Maxwell-Poisson, Poisson-lognormal,
Poisson-inverse-Gaussian, Poisson-Lindley, Sichel, generalized Waring,
Delaporte, Hermite, double Poisson, hyper-Poisson, discrete Weibull, gamma
count and Polya-Aeppli distributions, with density, distribution, quantile
and random-generation functions, and users can add their own families. Any
distribution parameter can be modeled as a function of covariates,
including penalized smooth terms, and effects can vary over time (temporal
instability). Models can include zero-inflated or hurdle components,
underreporting of counts, random parameters (with heterogeneity in their
means and variances), random-effects panel models (negative binomial,
Poisson-Lindley and negative multinomial), correlated random effects,
fixed effects, hierarchical models with nested or crossed random effects,
and finite mixtures and latent classes of any of the families, with
covariate-dependent class membership and one class per panel. Joint models
of a total count and its allocation across ordered or unordered
categories, and multivariate models of several count outcomes linked by
copulas or correlated random parameters, can use any of the count
families. Fitted models support predictions of expected counts and count
probabilities; confidence, prediction and tolerance intervals; marginal
effects and elasticities; likelihood-ratio tests, with boundary
corrections and a parametric bootstrap; tests for excess zeros, random
effects and temporal stability; comparison tables, rootograms, randomized
quantile residuals and cumulative residual (CURE) plots; the 'broom' and
'tidymodels' interfaces; and an interactive 'shiny' application. The forms
of the negative binomial are described by Greene (2008)
<doi:10.1016/j.econlet.2007.10.015>. For treatises on count models, see
Cameron and Trivedi (2013) <doi:10.1017/CBO9781139013567> and Hilbe (2011)
<doi:10.1017/CBO9780511973420>. For underreporting in count models, see
Wood et al. (2016) <doi:10.1016/j.aap.2016.06.013>. For estimating random
parameters by maximum simulated likelihood, see Greene and Hill (2010)
<doi:10.1108/S0731-9053(2010)26>, Gourieroux and Monfort (1996)
<doi:10.1093/0198774753.001.0001>, Train (2009)
<doi:10.1017/CBO9780511805271> and Hensher et al. (2015)
<doi:10.1017/CBO9781316136232>; for prediction in random parameter models,
Wood and Gayah (2025) <doi:10.1016/j.aap.2025.108147>. For random-effects
count models for panel data, see Hausman et al. (1984)
<doi:10.2307/1911191>; for correlated random effects, Mundlak (1978)
<doi:10.2307/1913646> and Wooldridge (2019)
<doi:10.1016/j.jeconom.2018.12.010>; for fixed effects, Wooldridge (1999)
<doi:10.1016/S0304-4076(98)00033-5>, Allison and Waterman (2002)
<doi:10.1111/1467-9531.00117> and Dhaene and Jochmans (2015)
<doi:10.1093/restud/rdv007>; for the likelihood approximations of
hierarchical models, Pinheiro and Bates (1995)
<doi:10.1080/10618600.1995.10474663>. For latent-class count regression,
see Wedel et al. (1993) <doi:10.1002/jae.3950080407> and Grün and Leisch
(2008) <doi:10.18637/jss.v028.i04>. For smoothing parameter estimation and
tests of smooth terms, see Wood and Fasiolo (2017)
<doi:10.1111/biom.12666> and Wood (2013) <doi:10.1093/biomet/ass048>; for
temporal instability, Mannering (2018) <doi:10.1016/j.amar.2017.10.002>.
For joint models of a total count and its allocation, see Shabab et al.
(2026) <doi:10.1016/j.amar.2026.100440>; for multivariate count models, Ma
et al. (2008) <doi:10.1016/j.aap.2007.11.002> and Nikoloulopoulos and
Karlis (2010) <doi:10.1080/03610910903391262>. For likelihood-ratio tests
on the boundary of the parameter space, see Self and Liang (1987)
<doi:10.1080/01621459.1987.10478472>; for the test of zero modification,
Wilson and Einbeck (2019) <doi:10.1177/1471082X18762277>; for tolerance
intervals, Young (2010) <doi:10.18637/jss.v036.i05>; for randomized
quantile residuals, Dunn and Smyth (1996)
<doi:10.1080/10618600.1996.10474708>; and for rootograms, Kleiber and
Zeileis (2016) <doi:10.1080/00031305.2016.1173590>.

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
