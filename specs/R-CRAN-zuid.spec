%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  zuid
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Universally Unique Identifiers, Their Encodings and Their Kin

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1
Requires:         R-core >= 4.1

%description
Parses, validates, inspects and generates universally unique identifiers
(UUIDs) of every version defined by RFC 9562 <doi:10.17487/RFC9562>, and
re-encodes them in alternative text forms such as Crockford base32,
base36, base58, base62, base64url, Proquint and Niceware words. The same
functions read the fields and creation time of related identifier formats:
Universally Unique Lexicographically Sortable Identifiers (ULID), TypeID,
Universally Unique Prefixed Lexicographically Sortable Identifiers (UPID),
SCRU128 and SCRU64 (Sortable, Clock and Random number-based Unique
identifiers), K-Sortable Unique Identifiers (KSUID), Snowflake, XID,
'MongoDB' ObjectId, NanoID, Cuid2, Sqids and content identifiers (CID).
Detection never assumes a format that the input does not prove.
Identifiers are generated from the operating system's entropy source,
never from R's random number generator. No other package is needed at run
time.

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
