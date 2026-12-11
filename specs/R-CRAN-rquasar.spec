%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  rquasar
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Survey Microdata to Publication Tables with a 'Rust' Backend

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.2
Requires:         R-core >= 4.2
BuildRequires:    R-CRAN-R6 
BuildRequires:    R-CRAN-yaml 
BuildRequires:    R-CRAN-cli 
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-CRAN-purrr 
BuildRequires:    R-CRAN-glue 
BuildRequires:    R-CRAN-gt 
BuildRequires:    R-CRAN-gtsummary 
BuildRequires:    R-CRAN-broom 
BuildRequires:    R-CRAN-ggplot2 
BuildRequires:    R-CRAN-plotly 
BuildRequires:    R-CRAN-htmlwidgets 
BuildRequires:    R-CRAN-DBI 
BuildRequires:    R-CRAN-rmarkdown 
BuildRequires:    R-stats 
BuildRequires:    R-tools 
BuildRequires:    R-utils 
Requires:         R-CRAN-R6 
Requires:         R-CRAN-yaml 
Requires:         R-CRAN-cli 
Requires:         R-CRAN-rlang 
Requires:         R-CRAN-purrr 
Requires:         R-CRAN-glue 
Requires:         R-CRAN-gt 
Requires:         R-CRAN-gtsummary 
Requires:         R-CRAN-broom 
Requires:         R-CRAN-ggplot2 
Requires:         R-CRAN-plotly 
Requires:         R-CRAN-htmlwidgets 
Requires:         R-CRAN-DBI 
Requires:         R-CRAN-rmarkdown 
Requires:         R-stats 
Requires:         R-tools 
Requires:         R-utils 

%description
Reads survey microdata in the formats used by statistical offices ('SPSS',
'Stata', 'SAS', fixed-width files with record layouts, 'Excel', 'dBase',
'Parquet'), recodes survey missing values, builds codebooks and produces
weighted tabulations with design-based standard errors (via 'survey',
Lumley (2004) <doi:10.18637/jss.v009.i08>), regression tables and plots
from a single registered context. Poverty measures of the Foster, Greer
and Thorbecke (1984) <doi:10.2307/1913475> family and inequality indices
(Gini, Theil, Atkinson) are estimated with linearization or
replicate-weight standard errors (Langel and Tille (2013)
<doi:10.1111/j.1467-985X.2012.01048.x>), by domain. Large delimited files
are filtered, grouped and converted to 'Parquet' in bounded memory by a
'Rust' backend built on 'Polars'.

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
