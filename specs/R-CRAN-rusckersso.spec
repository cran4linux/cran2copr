%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  rusckersso
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Sign People in Through a 'Ruscker' Portal

License:          Apache License (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1
Requires:         R-core >= 4.1
BuildArch:        noarch
BuildRequires:    R-CRAN-jose >= 1.2.0
BuildRequires:    R-CRAN-httr2 >= 1.1.0
BuildRequires:    R-CRAN-rlang >= 1.0.0
BuildRequires:    R-CRAN-jsonlite 
BuildRequires:    R-CRAN-openssl 
Requires:         R-CRAN-jose >= 1.2.0
Requires:         R-CRAN-httr2 >= 1.1.0
Requires:         R-CRAN-rlang >= 1.0.0
Requires:         R-CRAN-jsonlite 
Requires:         R-CRAN-openssl 

%description
Helpers for R web applications that need to know who is using them, when
the people are managed by a 'Ruscker' portal <https://ruscker.com/>.
Applications hosted inside the portal read the identity that the portal's
proxy adds to every request. 'shiny' and 'plumber2' applications running
elsewhere sign people in through the portal's 'OpenID Connect' provider
(authorization code flow with 'PKCE', 'ES256'-signed ID tokens), using
'httr2' for HTTP and 'jose' for signature verification. The provider and
its claims are described at <https://ruscker.com/authentication.html>.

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
