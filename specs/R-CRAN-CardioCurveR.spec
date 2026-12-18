%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  CardioCurveR
%global packver   2.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          2.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          Nonlinear Modeling of R-R Interval Dynamics

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5
Requires:         R-core >= 3.5
BuildRequires:    R-CRAN-ggplot2 >= 3.5.1
BuildRequires:    R-CRAN-signal >= 1.8.1
BuildRequires:    R-CRAN-data.table >= 1.16.4
BuildRequires:    R-graphics 
BuildRequires:    R-CRAN-Matrix 
BuildRequires:    R-CRAN-nlme 
BuildRequires:    R-CRAN-numDeriv 
BuildRequires:    R-parallel 
BuildRequires:    R-CRAN-patchwork 
BuildRequires:    R-CRAN-Rcpp 
BuildRequires:    R-stats 
BuildRequires:    R-tools 
BuildRequires:    R-utils 
Requires:         R-CRAN-ggplot2 >= 3.5.1
Requires:         R-CRAN-signal >= 1.8.1
Requires:         R-CRAN-data.table >= 1.16.4
Requires:         R-graphics 
Requires:         R-CRAN-Matrix 
Requires:         R-CRAN-nlme 
Requires:         R-CRAN-numDeriv 
Requires:         R-parallel 
Requires:         R-CRAN-patchwork 
Requires:         R-CRAN-Rcpp 
Requires:         R-stats 
Requires:         R-tools 
Requires:         R-utils 

%description
Tools to analyse beat-to-beat R-R interval (RRi) recordings from the raw
file to the final results. Reads the exports of common heart rate
monitors, Garmin 'FIT' files and electrocardiogram software in any unit,
detects R peaks in raw electrocardiograms in 'EDF' or 'BDF' format with
the Pan and Tompkins (1985) algorithm <doi:10.1109/TBME.1985.325532>,
detects and corrects artifacts, filters, detrends and resamples the
signal, and computes time-domain, frequency-domain (Welch, Lomb-Scargle
and wavelet) and nonlinear heart rate variability indices. Implements the
dual-logistic model of the drop and recovery of RRi during exercise
described by Castillo-Aguilar et al. (2025)
<doi:10.1038/s41598-025-93654-6>, with sandwich and block-bootstrap
uncertainty, and models of exercise-related changes in the mean,
variability and spectral composition of RRi (BAND; Castillo-Aguilar et
al., 2026 <doi:10.3390/technologies14090528>), of fast and slow
autonomic-like drives of an integrate-and-fire pacemaker (SPARK;
<doi:10.64898/2026.11.06.764976>) and of departure from and return to rest
(STATE; <doi:10.64898/2026.11.02.763675>). Also includes classic models:
heart rate recovery indices and time constants (Imai et al., 1994
<doi:10.1016/0735-1097(94)90150-3>), autoregressive spectra, the integral
pulse frequency modulation pacemaker (Mateo and Laguna, 2000
<doi:10.1109/10.855925>) and the inverse Gaussian point-process model of
heartbeats (Barbieri et al., 2005 <doi:10.1152/ajpheart.00482.2003>).
Parameters of every model come in one tidy format, with tables for
publication and model comparison by information criteria. Recordings are
screened with quality checks, groups are summarised with mean curves and
confidence intervals and compared with linear, linear mixed or nonlinear
mixed models (Lindstrom and Bates, 1990 <doi:10.2307/2532087>), a methods
paragraph with references is drafted from the analysis objects, and each
recording can get a self-contained HTML report. Whole studies can be
processed in batch from R or from the command line, single recordings can
be explored in an interactive 'shiny' app, and every figure is a
customisable 'ggplot2' object.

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
