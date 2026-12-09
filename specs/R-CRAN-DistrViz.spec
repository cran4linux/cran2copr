%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  DistrViz
%global packver   1.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          Green Eyes, Flower Plots and Heatmaps for Distributional Data

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.0.0
Requires:         R-core >= 4.0.0
BuildArch:        noarch
BuildRequires:    R-CRAN-ggplot2 >= 3.4.0
BuildRequires:    R-CRAN-HistDAWass >= 1.0.10
BuildRequires:    R-CRAN-DDAWASS >= 1.0.0
BuildRequires:    R-methods 
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-stats 
BuildRequires:    R-grDevices 
BuildRequires:    R-utils 
Requires:         R-CRAN-ggplot2 >= 3.4.0
Requires:         R-CRAN-HistDAWass >= 1.0.10
Requires:         R-CRAN-DDAWASS >= 1.0.0
Requires:         R-methods 
Requires:         R-CRAN-rlang 
Requires:         R-stats 
Requires:         R-grDevices 
Requires:         R-utils 

%description
Graphical tools for distributional data tables, where each cell is a
distribution: matrices of histograms ('HistDAWass' MatH objects), matrices
of discrete distributions ('DDAWASS' MatD objects) or raw and tabulated
discrete data. It draws Green Eyes plots, circular displays of all the
distributions observed on a statistical unit, also placed on the factorial
plane of a quantile-based principal component analysis (with an
interactive version based on 'ggiraph'); difference eyes, showing where
the quantile functions of a unit depart from the Wasserstein barycenter;
flower plots, where each variable is a stem with petals as wide as the
probabilities of its values; and distributional heatmaps, where each cell
shows a whole distribution and rows and columns are ordered by
Wasserstein-based hierarchical clustering. Variables can be ordered by the
shortest Hamiltonian cycle on a correlation distance. Green Eyes plots
were introduced in Crocetta, Irpino, Antonucci and Marin (2025)
<doi:10.1007/s11135-024-01956-0>; the Wasserstein statistics follow Irpino
and Verde (2015) <doi:10.1007/s11634-014-0176-4>.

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
