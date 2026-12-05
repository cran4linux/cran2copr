%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  zuhttp
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Minimal HTTP Client Using Native System TLS

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.5
Requires:         R-core >= 3.5
BuildRequires:    R-CRAN-zujson >= 0.1.0
Requires:         R-CRAN-zujson >= 0.1.0

%description
A small client for the Hypertext Transfer Protocol (HTTP/1.1 and HTTP/2),
over plain connections and over Transport Layer Security (TLS), that uses
the operating system's own TLS implementation and certificate trust store
instead of a bundled cryptography library or certificate bundle:
'Schannel' on 'Windows', Apple's native TLS on 'macOS', and 'OpenSSL'
elsewhere. Provides a total request timeout, cancellation from 'R' with an
interrupt, connection reuse, streaming of response bodies to files or
callbacks, structured error conditions, and a pluggable transport layer
for testing without a network. Intended as a focused alternative to full
multi-protocol clients for packages that only need reliable HTTP requests.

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
