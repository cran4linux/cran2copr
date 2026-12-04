%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  SeedCalc
%global packver   2.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          2.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          Seed Germination and Seedling Growth Indexes

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5
Requires:         R-core >= 3.5
BuildArch:        noarch
BuildRequires:    R-stats 
Requires:         R-stats 

%description
Functions to calculate seed germination and seedling emergence and growth
indexes. The main indexes for germination and seedling emergence,
considering the time for seed germinate are: T10, T50 and T90, in Farooq
et al. (2005) <doi:10.1111/j.1744-7909.2005.00031.x>; and MGT, in
Labouriau (1983). Considering the germination speed are: Germination Speed
Index, in Maguire (1962) <doi:10.2135/cropsci1962.0011183X000200020033x>,
Mean Germination Rate, in Labouriau (1983); considering the homogeneity of
germination are: Coefficient of Variation of the Germination Time, in
Carvalho et al. (2005) <doi:10.1590/S0100-84042005000300018>, and Variance
of Germination, in Labouriau (1983); Uncertainty, in Labouriau and
Valadares (1976); and Synchrony, in Primack (1980) <doi:10.2307/2259460>.
The main seedling indexes are Growth, in Sako (2001), Uniformity, in Sako
(2001) and Castan et al. (2018) <doi:10.1590/1678-992x-2016-0401>; and
Vigour, in Sako (2001).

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
