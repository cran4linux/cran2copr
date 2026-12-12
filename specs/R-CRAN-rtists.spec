%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  rtists
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Tissue Integrity Superimposed on Tractography Streamlines

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-cli 
BuildRequires:    R-CRAN-fiber 
BuildRequires:    R-CRAN-htmlwidgets 
BuildRequires:    R-CRAN-jsonlite 
BuildRequires:    R-CRAN-S7 
Requires:         R-CRAN-cli 
Requires:         R-CRAN-fiber 
Requires:         R-CRAN-htmlwidgets 
Requires:         R-CRAN-jsonlite 
Requires:         R-CRAN-S7 

%description
Interactive 3-D visualisation of tractography streamlines, bundles, and
bundle sets defined in the 'fiber' package. Aesthetics such as line colour
can be mapped to per-point, per-streamline, or per-bundle metadata, or
derived from the local fibre orientation. The 'three.js' backend renders
scalable tube and line geometries with legends and tooltips, while the
'ggplot2' backend produces static arclength plots; both share a common
colour vocabulary. See Dell'Acqua, F., Descoteaux, M. and Leemans, A.
(2024) "Handbook of Diffusion MR Tractography"
<doi:10.1016/C2018-0-02520-7> for more about the mathematical and
computational underpinnings of diffusion magnetic resonance imaging (MRI)
tractography.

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
