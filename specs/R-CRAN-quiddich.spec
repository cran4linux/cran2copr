%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  quiddich
%global packver   1.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          QUick IDentification of DIagnostic CHaracters

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 0.12.0
Requires:         R-core >= 0.12.0
BuildArch:        noarch
BuildRequires:    R-CRAN-ape >= 5.2
Requires:         R-CRAN-ape >= 5.2

%description
Provides tools for an automated identification of diagnostic molecular
characters, i.e. such columns in a given nucleotide or amino acid
alignment that allow to distinguish taxa from each other. These characters
can then be used to complement the formal descriptions of the taxa, which
are often based on morphological and anatomical features. Especially for
morphologically cryptic species, this will be helpful. QUIDDICH
distinguishes between four different types of diagnostic characters. For
more information, see "Kuehn, A.L., Haase, M. 2019. QUIDDICH: QUick
IDentification of DIagnostic CHaracters."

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
