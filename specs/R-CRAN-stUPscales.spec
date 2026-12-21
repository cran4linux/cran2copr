%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  stUPscales
%global packver   1.0.5.7
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.0.5.7
Release:          1%{?dist}%{?buildtag}
Summary:          Spatio-Temporal Uncertainty Propagation Across Multiple Scales

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildArch:        noarch
BuildRequires:    R-CRAN-EmiStatR >= 1.2.6
BuildRequires:    R-graphics 
BuildRequires:    R-grDevices 
BuildRequires:    R-CRAN-mAr 
BuildRequires:    R-methods 
BuildRequires:    R-CRAN-lmom 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-data.table 
BuildRequires:    R-CRAN-DescTools 
BuildRequires:    R-CRAN-doParallel 
BuildRequires:    R-CRAN-foreach 
BuildRequires:    R-CRAN-gstat 
BuildRequires:    R-CRAN-ggplot2 
BuildRequires:    R-CRAN-hydroGOF 
BuildRequires:    R-CRAN-lattice 
BuildRequires:    R-CRAN-moments 
BuildRequires:    R-CRAN-msm 
BuildRequires:    R-parallel 
BuildRequires:    R-CRAN-raster 
BuildRequires:    R-CRAN-sp 
BuildRequires:    R-CRAN-spacetime 
BuildRequires:    R-CRAN-xts 
BuildRequires:    R-CRAN-zoo 
Requires:         R-CRAN-EmiStatR >= 1.2.6
Requires:         R-graphics 
Requires:         R-grDevices 
Requires:         R-CRAN-mAr 
Requires:         R-methods 
Requires:         R-CRAN-lmom 
Requires:         R-stats 
Requires:         R-utils 
Requires:         R-CRAN-data.table 
Requires:         R-CRAN-DescTools 
Requires:         R-CRAN-doParallel 
Requires:         R-CRAN-foreach 
Requires:         R-CRAN-gstat 
Requires:         R-CRAN-ggplot2 
Requires:         R-CRAN-hydroGOF 
Requires:         R-CRAN-lattice 
Requires:         R-CRAN-moments 
Requires:         R-CRAN-msm 
Requires:         R-parallel 
Requires:         R-CRAN-raster 
Requires:         R-CRAN-sp 
Requires:         R-CRAN-spacetime 
Requires:         R-CRAN-xts 
Requires:         R-CRAN-zoo 

%description
Integrated environmental modelling requires coupling sub-models at
different spatial and temporal scales, thus accounting for change of
support procedures (aggregation and disaggregation). We contribute to
state-of-the-art open source tools that support uncertainty propagation
analysis in temporal and spatio-temporal domains. We implement the tool
for uncertainty propagation in environmental modelling, with examples in
the urban water domain. The main functionalities of the class setup() and
the methods and functions MC.setup(), MC.sim(), MC.analysis(),
MC.analysis_generic() and Agg.t() are contained, which are used for
setting up, running and analysing Monte Carlo uncertainty propagation
simulations, and for spatio-temporal aggregation. We also implement
functionalities to model and predict variables that vary in space and
time. 'stUPscales' takes uncertainty characterisation and propagation a
step further by including temporal and spatio- temporal auto- and
cross-correlation, resulting in more realistic (spatio-)temporal series of
environmental variables. Due to its modularity, the package allows the
implementation of additional methods and functions for spatio-temporal
disaggregation of model inputs and outputs, when linking models across
multiple space-time scales. Methods are described in Torres-Matallana,
Leopold and Heuvelink (2018) <doi:10.3390/w10070837>.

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
