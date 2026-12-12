%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  semCTA
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Confirmatory Tetrad Analysis for 'lavaan' Models

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-lavaan >= 0.6.17
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-CRAN-lavaan >= 0.6.17
Requires:         R-stats 
Requires:         R-utils 

%description
Confirmatory tetrad analysis (CTA) for structural equation models
specified in 'lavaan'. The package finds the vanishing tetrads implied by
a model, removes redundant tetrads, and computes the simultaneous
chi-square test of Bollen (1990) <doi:10.1177/0049124190019001003> and
Bollen and Ting (1993) <doi:10.2307/271009> for covariances or
correlations, under normal theory or distribution-free asymptotics, and
for ordinal data through polychoric correlations following Hipp and Bollen
(2003) <doi:10.1111/j.0081-1750.2003.00133.x>. It also provides nested
tetrad tests, power calculations from the noncentrality parameter, and the
bootstrap p-value of Bollen and Ting (1998)
<doi:10.1177/0049124198027001002>. Applications to causal indicators
follow Bollen and Ting (2000) <doi:10.1037/1082-989X.5.1.3>.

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
