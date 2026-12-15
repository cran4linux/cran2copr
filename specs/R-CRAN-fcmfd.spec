%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  fcmfd
%global packver   0.2.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.0
Release:          1%{?dist}%{?buildtag}
Summary:          Fuzzy C-Means for Fuzzy Data

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5
Requires:         R-core >= 3.5
BuildArch:        noarch
BuildRequires:    R-stats 
BuildRequires:    R-graphics 
Requires:         R-stats 
Requires:         R-graphics 

%description
Implements fuzzy c-means clustering for fuzzy data represented as
triangular fuzzy numbers (TFNs), with a weighted distance between centers
and spreads and automatic selection of the number of clusters using the
Xie-Beni validity index. Crisp ordinal Likert-type data can be converted
to TFNs with symmetric or user-supplied asymmetric dictionaries. The
methods follow D'Urso, 'Disegna', 'Massari' and 'Osti' (2016)
<doi:10.1016/j.tourman.2016.03.018>, which adapts the model of Coppi,
D'Urso and Giordani (2012) <doi:10.1016/j.csda.2010.09.013>; the validity
index is that of Xie and Beni (1991) <doi:10.1109/34.85677>.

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
