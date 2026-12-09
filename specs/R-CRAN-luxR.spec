%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  luxR
%global packver   0.2.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.0
Release:          1%{?dist}%{?buildtag}
Summary:          Underwater Light and Aquatic Visual Ecology

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.2.0
Requires:         R-core >= 4.2.0
BuildArch:        noarch
BuildRequires:    R-graphics 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-Rdpack 
Requires:         R-graphics 
Requires:         R-stats 
Requires:         R-utils 
Requires:         R-CRAN-Rdpack 

%description
Models underwater light fields and what aquatic animals can see in them.
Propagates spectral irradiance through the water column via Beer-Lambert
attenuation, computes photosynthetically active radiation (PAR), and
converts between energy and photon-flux units. Provides the 'lux_spectrum'
S3 class for unit-safe spectral arithmetic and format readers for TriOS
RAMSES and Ocean Optics instruments. The optional 'lightr' package parses
further instrument formats into strict native records; explicit
measurement, scale, calibration, and resampling policies govern conversion
via read_spectrum(). Spectra convert to and from the generic spectral
classes of the optional 'photobiology' package, which also serves as the
reference implementation against which spectral integration and photometry
are validated. Includes visual ecology utilities: visual-pigment templates
of Govardovskii et al. (2000) <doi:10.1017/S0952523800174036>,
photoreceptor quantum catch, colour discrimination in just-noticeable
differences under the receptor-noise model of Vorobyev and Osorio (1998)
<doi:10.1098/rspb.1998.0302>, Secchi depth, and contrast-threshold
distance scenarios, which are explicitly not validated.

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
