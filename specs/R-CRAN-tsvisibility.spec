%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  tsvisibility
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Visibility Graphs and Partial Visibility Curves of Time Series

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5.0
Requires:         R-core >= 3.5.0
BuildArch:        noarch
BuildRequires:    R-graphics 
BuildRequires:    R-stats 
Requires:         R-graphics 
Requires:         R-stats 

%description
Maps time series into complex networks with the natural visibility
algorithm of Lacasa et al. (2008) <doi:10.1073/pnas.0709247105> and the
horizontal visibility algorithm of Luque et al. (2009)
<doi:10.1103/PhysRevE.80.046103>, using fast exact algorithms. Provides
degree statistics, exact results for uncorrelated and periodic series,
Feigenbaum graphs (Luque et al., 2011) <doi:10.1371/journal.pone.0022411>,
time irreversibility, sequential visibility motifs and plotting tools. It
also implements the basins of visibility, the total visibility number and
the partial visibility curve of Nuño and Muñoz (2020)
<doi:10.1016/j.chaos.2019.109537>, computed with a genetic algorithm, a
greedy heuristic or an exact integer linear programming formulation,
together with the analytical partial visibility curves of the period
doubling cascades of the logistic map.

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
