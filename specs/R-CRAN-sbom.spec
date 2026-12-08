%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  sbom
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Create, Read and Validate Software Bills of Materials

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.5.0
Requires:         R-core >= 4.5.0
BuildArch:        noarch
BuildRequires:    R-CRAN-cli >= 3.6.6
BuildRequires:    R-CRAN-jsonlite >= 2.0.0
BuildRequires:    R-CRAN-xml2 >= 1.6.0
BuildRequires:    R-CRAN-renv >= 1.3.1
BuildRequires:    R-utils 
Requires:         R-CRAN-cli >= 3.6.6
Requires:         R-CRAN-jsonlite >= 2.0.0
Requires:         R-CRAN-xml2 >= 1.6.0
Requires:         R-CRAN-renv >= 1.3.1
Requires:         R-utils 

%description
Create software bills of materials for 'R' packages, projects and 'Shiny'
apps from installed libraries, package sources, 'renv' lockfiles, 'Posit
Connect' manifests and 'Nix' environments written by 'rix', including the
system libraries and bundled code that packages carry. Write them as
'CycloneDX' 1.4 to 1.7 documents, Software Package Data Exchange ('SPDX')
2.2, 2.3 and 3.0.1 documents or Software Identification ('SWID') tags, or
as a comma-separated values (CSV) inventory, and read and combine bills of
materials that any tool wrote. Check each document against the schema that
its specification publishes, or structural rules where that schema is not
bundled, against integrity rules, and against the minimum elements of the
National Telecommunications and Information Administration (NTIA). On
request, list the security advisories that Open Source Vulnerabilities
('OSV') publishes for the exact package versions.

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
