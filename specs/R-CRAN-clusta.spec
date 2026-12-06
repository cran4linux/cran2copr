%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  clusta
%global packver   1.0-1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.0.1
Release:          1%{?dist}%{?buildtag}
Summary:          Spectral, Distribution-Aware and Dynamic-Programming Clustering

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-stats 
BuildRequires:    R-graphics 
BuildRequires:    R-grDevices 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-fitdistrplus 
Requires:         R-stats 
Requires:         R-graphics 
Requires:         R-grDevices 
Requires:         R-utils 
Requires:         R-CRAN-fitdistrplus 

%description
Provides dynamic-programming clustering methods for one or more variables.
For one variable, the package finds the globally optimal contiguous
partition for the stated objective. Multivariate methods use projection,
separating directions, sequence order, graph structure, or spectral
unfolding. The main method is Spectral Mathematical Programming Dynamic
Programming clustering, or S-MPDP. It unfolds non-convex data into one
ordered signal and places cluster boundaries with a distribution-aware
dynamic program. The package also provides cluster diagnostics, stability
analysis, evaluation metrics, comparison methods, benchmark datasets, and
base or 'ggplot2' figures. The distribution-aware dynamic-programming
component follows Khan, Khan and Ahsan (2002)
<doi:10.1177/0008068320020518>, Reddy and Khan (2018)
<doi:10.1080/03610926.2018.1473609>, and Reddy and Khan (2020)
<doi:10.1111/anzs.12301>. The exact one-dimensional clustering comparison
follows Wang and Song (2011) <doi:10.32614/RJ-2011-015>. The spectral
graph component builds on Shi and Malik (2000) <doi:10.1109/34.868688>,
Ng, Jordan and Weiss (2002)
<https://papers.nips.cc/paper/2092-on-spectral-clustering-analysis-and-an-algorithm>,
and Zelnik-Manor and Perona (2004)
<https://papers.nips.cc/paper/2619-self-tuning-spectral-clustering>.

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
