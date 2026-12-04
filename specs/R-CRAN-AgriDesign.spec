%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  AgriDesign
%global packver   1.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          Design and Analysis of Agricultural Experiments

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-graphics 
BuildRequires:    R-grDevices 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-graphics 
Requires:         R-grDevices 
Requires:         R-stats 
Requires:         R-utils 

%description
Plans and analyses agricultural experiments with classical designs:
completely randomised, randomised complete blocks (also generalised),
Latin, Graeco-Latin and Youden squares, balanced, cyclic, alpha (Patterson
and Williams (1976) <doi:10.1093/biomet/63.1.83>) and lattice incomplete
blocks, augmented designs, factorials, split-plots, strip-plots,
split-split-plots and nested designs, with or without covariates. Each
analysis of variance tests every term against its own error stratum, with
Satterthwaite (1946) <doi:10.2307/3002019> degrees of freedom for pooled
errors; least-squares means are separated with eleven multiple-comparison
procedures, among them Dunnett (1955)
<doi:10.1080/01621459.1955.10501294>, and compact letters, with simple
effects, trends and contrasts. It checks the assumptions, offers
transformations and rank-based alternatives, recovers inter-block
information by restricted maximum likelihood (Patterson and Thompson
(1971) <doi:10.1093/biomet/58.3.545>), randomises field layouts with field
books and power calculations, draws publication figures and writes HTML
reports. It also includes plant breeding analyses (additive main effects
and multiplicative interaction, Gollob (1968) <doi:10.1007/BF02289676>;
stability, Eberhart and Russell (1966)
<doi:10.2135/cropsci1966.0011183X000600010011x>; line by tester; diallel,
Griffing (1956) <doi:10.1071/BI9560463>; North Carolina designs) and plant
pathology tools (area under the disease progress curve and stairs, Simko
and Piepho (2012) <doi:10.1094/PHYTO-07-11-0216>; soil heterogeneity).
Only base R is used.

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
