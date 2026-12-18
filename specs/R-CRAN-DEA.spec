%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  DEA
%global packver   1.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Data Envelopment Analysis

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.0.0
Requires:         R-core >= 4.0.0
BuildArch:        noarch
BuildRequires:    R-CRAN-lpSolveAPI 
BuildRequires:    R-stats 
BuildRequires:    R-graphics 
BuildRequires:    R-utils 
Requires:         R-CRAN-lpSolveAPI 
Requires:         R-stats 
Requires:         R-graphics 
Requires:         R-utils 

%description
Nonparametric efficiency measurement by data envelopment analysis.
Provides radial (Charnes-Cooper-Rhodes and Banker-Charnes-Cooper)
technical efficiency under constant, variable, non-increasing and
non-decreasing returns to scale and free disposal, the slacks-based
measure of Tone (2001), the additive model of Charnes and others (1985),
the directional distance function of Chambers, Chung and Fare (1996) and
the multiplicative model, all through one interface and one result object.
Efficiency estimates are accompanied by peers, slacks, returns-to-scale
classification, scale efficiency and the optimal multipliers, which can be
restricted by assurance regions and cone ratios.  Non-discretionary and
categorical variables, undesirable outputs under weak disposability, and
panel data with the Malmquist productivity index and window analysis are
supported. Because a single observation can move the frontier, an
efficiency ladder reports how much of a score rests on any one peer.  For
inference, bias-corrected estimates and confidence intervals come from the
smoothed homogeneous bootstrap of Simar and Wilson (1998) or from m out of
n subsampling (Simar and Wilson, 2011), which also supplies a test of
constant returns to scale for the sample as a whole, and the two-stage
regression of Simar and Wilson (2007) relates efficiency to environmental
variables.  Where prices are known, cost, revenue and Nerlovian profit
efficiency separate the technical component from the allocative one; where
they are not, cross-efficiency with the secondary goals of Doyle and Green
(1994) ranks units that a self-appraisal leaves tied.  A simulator with
closed-form true efficiencies lets every estimator be checked against the
truth.  This is a new implementation that replaces version 0.1-2 of 'DEA'
(Diaz-Martinez and Fernandez-Menendez, 2008), which had been archived on
CRAN; no code is shared with it.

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
