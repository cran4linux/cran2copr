%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  DelphiR
%global packver   0.1.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.1
Release:          1%{?dist}%{?buildtag}
Summary:          Statistical Analysis of Delphi Studies

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-ggplot2 >= 3.4.0
BuildRequires:    R-grDevices 
BuildRequires:    R-graphics 
BuildRequires:    R-CRAN-scales 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-CRAN-ggplot2 >= 3.4.0
Requires:         R-grDevices 
Requires:         R-graphics 
Requires:         R-CRAN-scales 
Requires:         R-stats 
Requires:         R-utils 

%description
Expert ratings collected in Delphi studies over one or more rounds and on
one or more indicators, such as impact and plausibility, are imported from
spreadsheets or survey exports, validated against the rating scale and
summarised through descriptive statistics, panel participation and
item-level dispersion measures. Consensus is assessed with the
interquartile-range criterion reviewed by von der Gracht (2012)
<doi:10.1016/j.techfore.2012.04.013>, and stability between rounds with
the Wilcoxon test or with a net-change criterion based on Scheibe, Skutsch
and Schofer (1975, ISBN:978-0-201-04294-8). Items are then classified as
consensus, unstable consensus, stable dissent or open, in order to
identify those to be submitted to a further round. The package also
provides data-entry templates, publication-quality figures and
self-contained round reports in HTML or 'Microsoft Word' format.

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
