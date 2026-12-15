%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  smbinning
%global packver   0.9
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.9
Release:          1%{?dist}%{?buildtag}
Summary:          Scoring Modeling and Optimal Binning

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.2.0
Requires:         R-core >= 3.2.0
BuildArch:        noarch
BuildRequires:    R-CRAN-sqldf 
BuildRequires:    R-CRAN-partykit 
BuildRequires:    R-CRAN-Formula 
BuildRequires:    R-CRAN-gsubfn 
Requires:         R-CRAN-sqldf 
Requires:         R-CRAN-partykit 
Requires:         R-CRAN-Formula 
Requires:         R-CRAN-gsubfn 

%description
A set of functions to build a scoring model from beginning to end, leading
the user to follow an efficient and organized development process,
reducing significantly the time spent on data exploration, variable
selection, feature engineering, binning and model selection among other
recurrent tasks. The package also incorporates monotonic and customized
binning, scaling capabilities that transforms logistic coefficients into
points for a better business understanding and calculates and visualizes
classic performance metrics of a classification model.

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
