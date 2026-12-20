%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  importinegi
%global packver   2.0.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          2.0.0
Release:          1%{?dist}%{?buildtag}
Summary:          Descargar datos del INEGI (censos, encuestas y capas geográficas)

License:          CC0
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1
Requires:         R-core >= 4.1
BuildArch:        noarch
BuildRequires:    R-CRAN-httr2 >= 1.0.0
BuildRequires:    R-CRAN-foreign 
BuildRequires:    R-CRAN-jsonlite 
Requires:         R-CRAN-httr2 >= 1.0.0
Requires:         R-CRAN-foreign 
Requires:         R-CRAN-jsonlite 

%description
Facilita la búsqueda, la descarga y la gestión de los datos abiertos que
publica el Instituto Nacional de Estadística y Geografía (INEGI) de México
<https://www.inegi.org.mx/>: microdatos y resultados de censos y
encuestas, y capas geográficas. Descarga los archivos del INEGI y los lee
en R: las tablas, como data.frame, y las capas, como objetos de clase
'sf'. Incluye el Censo de Población y Vivienda, el Conteo de Población y
Vivienda, la Encuesta Intercensal, la Encuesta Nacional de Ingresos y
Gastos de los Hogares (ENIGH) en sus tres series (tradicional, Nueva
construcción y Nueva serie), la Encuesta Nacional de Ocupación y Empleo
(ENOE), la Encuesta Telefónica de Ocupación y Empleo (ETOE), el Marco
Geoestadístico, la Red Nacional de Caminos, el Censo Nacional de Gobiernos
Municipales y Demarcaciones Territoriales de la Ciudad de México (CNGMD) y
el Censo Nacional de Derechos Humanos Federal (CNDHF). También muestra los
años, las bases de datos y las tablas que se pueden descargar, y consulta
el catálogo de proyectos estadísticos del INEGI y la documentación de cada
proyecto.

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
