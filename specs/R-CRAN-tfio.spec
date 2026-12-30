%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  tfio
%global packver   0.4.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.4.1
Release:          1%{?dist}%{?buildtag}
Summary:          Interface to 'TensorFlow IO'

License:          Apache License 2.0
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.1
Requires:         R-core >= 3.1
BuildArch:        noarch
BuildRequires:    R-CRAN-tensorflow >= 1.9
BuildRequires:    R-CRAN-tfdatasets >= 1.9
BuildRequires:    R-CRAN-reticulate >= 1.10
BuildRequires:    R-CRAN-forge 
BuildRequires:    R-CRAN-magrittr 
Requires:         R-CRAN-tensorflow >= 1.9
Requires:         R-CRAN-tfdatasets >= 1.9
Requires:         R-CRAN-reticulate >= 1.10
Requires:         R-CRAN-forge 
Requires:         R-CRAN-magrittr 

%description
Interface to 'TensorFlow IO', Datasets and filesystem extensions
maintained by `TensorFlow SIG-IO`
<https://github.com/tensorflow/community/blob/master/sigs/io/CHARTER.md>.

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
