%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  HMRisk
%global packver   1.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          Heavy Metal Contamination and Risk Indices for Environment and Food

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildArch:        noarch
BuildRequires:    R-stats 
BuildRequires:    R-graphics 
BuildRequires:    R-utils 
Requires:         R-stats 
Requires:         R-graphics 
Requires:         R-utils 

%description
Computes heavy metal pollution, ecological risk and human health risk
indices for soil, sediment, water and food crops from concentration data.
Background-based indices: contamination factor, degree of contamination
and potential ecological risk index (Hakanson 1980)
<doi:10.1016/0043-1354(80)90143-8>, modified degree of contamination
(Abrahim and Parker 2008) <doi:10.1007/s10661-007-9678-2>, pollution load
index (Tomlinson et al. 1980) <doi:10.1007/BF02414780>, 'geoaccumulation'
index, enrichment factor and 'Nemerow' index. Guideline-based indices:
mean 'ERM' quotient (Long et al. 1998) <doi:10.1002/etc.5620170428>, mean
'PEC' quotient (MacDonald et al. 2000) <doi:10.1007/s002440010075>, toxic
risk index (Zhang et al. 2016) <doi:10.1016/j.ecolind.2016.04.042> and
modified hazard quotient (Benson et al. 2018)
<doi:10.1016/j.mex.2018.03.005>. 'Speciation' indices from sequential
extraction: risk assessment code, individual and global contamination
factors (Ikem et al. 2003) <doi:10.1023/A:1025694315763>. Water indices:
heavy metal pollution index (Mohan et al. 1996)
<doi:10.1080/10934529609376357>, heavy metal evaluation index and
contamination index (Backman et al. 1998) <doi:10.1007/s002540050320>.
Soil-plant 'bioconcentration' and translocation factors, metal pollution
index, and 'USEPA-style' deterministic and Monte Carlo health risk
assessment (hazard quotient, hazard index, cancer risk) for soil, drinking
water and diet. Each index has a classification scheme whose source is
recorded, and the package ships documented reference tables: background
values, toxic response factors, sediment quality guidelines,
drinking-water limits and 'USEPA' toxicity values with per-value source
records.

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
