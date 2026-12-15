%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  plotomics
%global packver   0.3.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.3.0
Release:          1%{?dist}%{?buildtag}
Summary:          GPU-Accelerated Interactive Bioinformatics Plots

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildArch:        noarch
BuildRequires:    R-CRAN-htmltools 
BuildRequires:    R-CRAN-htmlwidgets 
BuildRequires:    R-CRAN-jsonlite 
Requires:         R-CRAN-htmltools 
Requires:         R-CRAN-htmlwidgets 
Requires:         R-CRAN-jsonlite 

%description
Draws interactive bioinformatics plots with a shared 'JavaScript' core and
exposes them to R through 'htmlwidgets'. They include volcano plots,
expression and clustered heatmaps, dot plots, stacked violins, embeddings,
spatial tissue maps, oncoprints, protein domain lollipops, Kaplan-Meier
curves, mutational signature profiles, UpSet plots, treemaps, networks,
genome-wide copy number, 'GISTIC' (Genomic Identification of Significant
Targets in Cancer) peaks, Manhattan and rainfall plots, copy number
heatmaps, karyotypes, Hi-C (genome-wide chromosome conformation capture)
contact matrices and a genome browser. The plots that hold the most data,
such as volcano plots, embeddings, expression heatmaps, Hi-C maps,
networks and Manhattan plots, draw on the graphics processing unit (GPU)
through 'WebGL'. Large numeric data reaches the browser as binary, so
plots of hundreds of thousands of points stay interactive in the browser,
the 'RStudio' Viewer, 'R Markdown', 'Quarto' and 'Shiny'.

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
