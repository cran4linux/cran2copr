%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  libipldr
%global packver   0.2.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.0
Release:          1%{?dist}%{?buildtag}
Summary:          R Bindings to 'Rust' 'IPLD' Libraries

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.2
Requires:         R-core >= 4.2

%description
Provides R bindings to decode DAG-CBOR (Directed Acyclic Graph Concise
Binary Object Representation) encoded data, CIDs (Content Identifiers),
and CAR (Content Addressable aRchive) files using the 'Rust' 'IPLD'
(InterPlanetary Linked Data) crates 'ipld-core'
<https://github.com/ipld/rust-ipld-core> and 'serde_ipld_dagcbor'
<https://github.com/ipld/serde_ipld_dagcbor>. This is especially useful
for working with data from 'IPFS' (InterPlanetary File System) and
'AtProto' (Bluesky) applications.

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
