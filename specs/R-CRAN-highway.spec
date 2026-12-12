%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  highway
%global packver   1.4.0-1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.4.0.1
Release:          1%{?dist}%{?buildtag}
Summary:          'Highway' 'C++' Headers for Portable 'SIMD' with Runtime Dispatch

License:          BSD_3_clause + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.4.0
Requires:         R-core >= 4.4.0

%description
Provides the header files of Google 'Highway'
<https://github.com/google/highway>, a 'C++' library for portable 'SIMD'
(single instruction, multiple data) programming, so that other packages
can use it through 'LinkingTo'. A kernel is written once and compiled for
several instruction sets, such as 'SSE2', 'SSE4', 'AVX2' and 'AVX-512' on
'x86-64' and 'NEON' and 'SVE' on 'ARM64', and the best one supported by
the running processor is chosen at run time, so binary packages need no
processor-specific compiler flags. Also provides a single-file
implementation of the dispatch runtime, error handling that never
terminates the R session, guards that turn 'C++' exceptions into R errors
or status codes at '.Call' and 'C' interfaces, and use_highway() to set up
a package.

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
