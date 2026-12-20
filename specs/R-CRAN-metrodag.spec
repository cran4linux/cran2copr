%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  metrodag
%global packver   0.3.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.3.0
Release:          1%{?dist}%{?buildtag}
Summary:          Monotone Schematic Layouts for Directed Acyclic Graphs

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-ggplot2 >= 3.4.0
BuildRequires:    R-CRAN-igraph 
BuildRequires:    R-CRAN-gtable 
BuildRequires:    R-grid 
BuildRequires:    R-grDevices 
BuildRequires:    R-stats 
BuildRequires:    R-tools 
BuildRequires:    R-utils 
Requires:         R-CRAN-ggplot2 >= 3.4.0
Requires:         R-CRAN-igraph 
Requires:         R-CRAN-gtable 
Requires:         R-grid 
Requires:         R-grDevices 
Requires:         R-stats 
Requires:         R-tools 
Requires:         R-utils 

%description
Draws causal directed acyclic graphs (DAGs) for epidemiology and causal
inference as publication figures in a schematic metro-map style. A
deterministic layered layout in the tradition of Sugiyama, Tagawa and Toda
(1981) <doi:10.1109/TSMC.1981.4308636> places variables and routes arrows
along vertical and diagonal tracks; labels, arrowheads and station
clearances are measured on the output device so exported figures stay
legible at manuscript sizes. Analysis roles (exposure, outcome, adjusted,
unobserved) annotate the same fixed geometry across analysis views, and
adjustment sets can optionally be checked with 'dagitty', the R interface
to 'DAGitty' described by Textor et al. (2016) <doi:10.1093/ije/dyw341>.
Figures are drawn with 'ggplot2'; layout computation is separate from
rendering and reports quantitative readability metrics.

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
