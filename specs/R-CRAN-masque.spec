%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  masque
%global packver   0.18.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.18.0
Release:          1%{?dist}%{?buildtag}
Summary:          Synthetic Copies of Confidential Data Tables

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.2.0
Requires:         R-core >= 4.2.0
BuildArch:        noarch
BuildRequires:    R-CRAN-data.table >= 1.15.0
BuildRequires:    R-CRAN-S7 >= 1.0.0
BuildRequires:    R-CRAN-digest >= 0.6.21
BuildRequires:    R-CRAN-cli 
BuildRequires:    R-CRAN-Matrix 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-withr 
Requires:         R-CRAN-data.table >= 1.15.0
Requires:         R-CRAN-S7 >= 1.0.0
Requires:         R-CRAN-digest >= 0.6.21
Requires:         R-CRAN-cli 
Requires:         R-CRAN-Matrix 
Requires:         R-stats 
Requires:         R-utils 
Requires:         R-CRAN-withr 

%description
Creates a synthetic copy of a confidential data table, so that analysis
code can be written and tested without the real values. By default, every
outcome and covariate is simulated independently, with no link to other
columns or to the real rows. Each numeric column keeps only an
eleven-point summary: its 1st percentile, deciles and 99th percentile. The
experimental design and the pattern of missing values are kept exactly,
and category labels, including those of the design and the treatments, are
replaced by codes. Columns that look like identifiers or free text are
left out. More of the real structure can be kept on request, at the cost
of disclosing more about the real data. With mode = "local" (for the data
owner's own use) or mode = "collaborate" (for sharing), numeric columns
are simulated from a Gaussian copula, which approximately preserves each
column's distribution and the correlations between them. In those modes,
treatment effects can also be mimicked by setting conditional = TRUE in
mask(). A folder of files or a multi-sheet workbook can be masked
together. Keys shared by the tables get the same codes in every table, so
the synthetic tables still join. Each run also returns a recipe, which
maps the codes back to the real labels. The recipe is as confidential as
the data and should stay with the data owner. apply_recipe() converts the
real data into the names and codes of the copy, so code written on the
copy runs on it unchanged, and unmask() converts results back to the real
labels. The package gives no formal privacy guarantee.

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
