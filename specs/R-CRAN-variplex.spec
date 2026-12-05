%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  variplex
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Analysis of Strong Dependency and Conflict Graphs of Variability Models

License:          LGPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildRequires:    R-CRAN-dplyr 
BuildRequires:    R-CRAN-igraph 
BuildRequires:    R-CRAN-jsonlite 
BuildRequires:    R-CRAN-Matrix 
BuildRequires:    R-methods 
BuildRequires:    R-CRAN-Rcpp 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-tibble 
BuildRequires:    R-tools 
BuildRequires:    R-utils 
Requires:         R-CRAN-dplyr 
Requires:         R-CRAN-igraph 
Requires:         R-CRAN-jsonlite 
Requires:         R-CRAN-Matrix 
Requires:         R-methods 
Requires:         R-CRAN-Rcpp 
Requires:         R-stats 
Requires:         R-CRAN-tibble 
Requires:         R-tools 
Requires:         R-utils 

%description
Computes and analyses the strong binary relationships of a variability
model (a feature model, or the configuration space of a system such as the
'Linux' kernel): which features require others, which exclude each other
and of which pairs at least one must be selected, in every valid
configuration. Models are read in the Universal Variability Language (UVL)
or as Boolean formulas in DIMACS format, such as those that 'KMax',
'KConfigReader', 'KconfigSampler' or 'TraVarT' produce from other
notations. A satisfiability solver ('Glucose') finds the relationships;
the resulting graphs are written as Pajek files and analysed with more
than one hundred functions that return tibbles: atomic sets, hierarchy,
conflicts, configuration and team planning, combinatorial testing, network
patterns and the evolution of a model through its versions. Rules that
involve three or more features at once are not represented in the graphs.
UVL models are translated into Boolean logic as in Heradio et al. (2027)
<doi:10.1016/j.scico.2026.103549>, the graphs are computed as in Heradio
et al. (2026) <doi:10.1016/j.softx.2026.102663> and analysed as networks
as in Sánchez-Ruiz et al. (2026) <doi:10.1007/978-3-032-40763-4_18>. A
companion data set of graphs for 5,709 models is described in Heradio et
al. (2026) <doi:10.5281/zenodo.17277788>.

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
