%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  detectseparation
%global packver   0.5.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.5.0
Release:          1%{?dist}%{?buildtag}
Summary:          Detect and Check for Separation and Infinite Maximum Likelihood Estimates

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.3.0
Requires:         R-core >= 3.3.0
BuildArch:        noarch
BuildRequires:    R-CRAN-ROI 
BuildRequires:    R-CRAN-ROI.plugin.lpsolve 
BuildRequires:    R-CRAN-lpSolveAPI 
Requires:         R-CRAN-ROI 
Requires:         R-CRAN-ROI.plugin.lpsolve 
Requires:         R-CRAN-lpSolveAPI 

%description
Provides pre-fit methods for detecting separation and assessing whether a
finite likelihood maximizer exists in binomial- and Poisson-response
generalized linear models. Separation detection can optionally distinguish
complete from quasi-complete separation in binomial models. Both detection
methods can be supplied directly to glm() and classify maximum likelihood
estimates of individual regression parameters.  The result of either
method can be used to classify estimates of linear combinations,
accounting for aliasing in the original parameterization.  Following
Kosmidis (2026) <doi:10.48550/arXiv.2612.17104>, estimates are classified
as finite if they stay bounded along every likelihood-maximizing sequence,
as diverging if they tend to positive or negative infinity along every
such sequence, or as indeterminate. Supported binomial links include
logit, probit, complementary log-log, cauchit and log. Poisson models
require a continuous, strictly increasing inverse link from the real line
onto the positive real numbers, as in log-linear regression. The pre-fit
methods use linear programming, including the separation tests of Konis
(2007)
<https://ora.ox.ac.uk/objects/uuid:8f9ee0d0-d78e-4101-9ab4-f9cbceed2a2a>,
with 'ROI' or 'lpSolveAPI'. In log-binomial models, geometric separation
and the existence of a finite likelihood maximizer are assessed
separately.  The finiteness check follows Schwendinger et al. (2021)
<doi:10.1007/s00180-021-01084-5>. Post-fit diagnostics apply to binomial
and Poisson models, and to multinomial models such as the
baseline-category and adjacent-category logit models fitted with the
methods in the 'brglm2' R package <doi:10.32614/CRAN.package.brglm2>. They
refit the model with increasing limits on iteratively reweighted least
squares iterations and monitor ratios of estimated standard errors
relative to the first iteration. Growth in these ratios can indicate
separation, following Lesaffre and Albert (1989)
<doi:10.1111/j.2517-6161.1989.tb01752.x>.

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
