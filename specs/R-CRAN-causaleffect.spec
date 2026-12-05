%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  causaleffect
%global packver   1.4.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.4.1
Release:          1%{?dist}%{?buildtag}
Summary:          Deriving Expressions of Joint Interventional Distributions and Transport Formulas in Causal Models

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.2
Requires:         R-core >= 4.2
BuildArch:        noarch

%description
Provides identification of (conditional) causal effects via the ID(C)
algorithm of Shpitser and Pearl (2006)
<https://ftp.cs.ucla.edu/pub/stat_ser/r327.pdf>,
<http://ftp.cs.ucla.edu/pub/stat_ser/r329-uai.pdf>. See (Tikka and
Karvanen, 2017) <doi:10.18637/jss.v076.i12> for a summary of these
algorithms and implementation details. Also supports transportability from
multiple domains with limited experiments (Bareinboim and Pearl, 2014)
<http://ftp.cs.ucla.edu/pub/stat_ser/r443.pdf>, selection bias recovery
(Bareinboim and Tian, 2015)
<http://ftp.cs.ucla.edu/pub/stat_ser/r445.pdf>, identification using
surrogate outcomes (Tikka and Karvanen, 2018)
<doi:10.1016/j.ijar.2019.02.007> and pruning (Tikka and Karvanen, 2018)
<https://www.jmlr.org/papers/v18/17-563.html>. All of the previously
mentioned algorithms are based on an algorithm by Tian (2002)
<http://ftp.cs.ucla.edu/pub/stat_ser/r309.pdf>.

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
