%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  realestatebr
%global packver   1.3.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          1.3.0
Release:          1%{?dist}%{?buildtag}
Summary:          Import Brazilian Real Estate Data into R

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-GetBCBData >= 0.9.5
BuildRequires:    R-CRAN-cli 
BuildRequires:    R-CRAN-dplyr 
BuildRequires:    R-CRAN-httr 
BuildRequires:    R-CRAN-janitor 
BuildRequires:    R-CRAN-jsonlite 
BuildRequires:    R-CRAN-lubridate 
BuildRequires:    R-CRAN-purrr 
BuildRequires:    R-CRAN-readr 
BuildRequires:    R-CRAN-readxl 
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-CRAN-rvest 
BuildRequires:    R-CRAN-stringr 
BuildRequires:    R-CRAN-tibble 
BuildRequires:    R-CRAN-tidyr 
BuildRequires:    R-CRAN-tidyxl 
BuildRequires:    R-CRAN-xml2 
BuildRequires:    R-CRAN-yaml 
BuildRequires:    R-CRAN-zoo 
Requires:         R-CRAN-GetBCBData >= 0.9.5
Requires:         R-CRAN-cli 
Requires:         R-CRAN-dplyr 
Requires:         R-CRAN-httr 
Requires:         R-CRAN-janitor 
Requires:         R-CRAN-jsonlite 
Requires:         R-CRAN-lubridate 
Requires:         R-CRAN-purrr 
Requires:         R-CRAN-readr 
Requires:         R-CRAN-readxl 
Requires:         R-CRAN-rlang 
Requires:         R-CRAN-rvest 
Requires:         R-CRAN-stringr 
Requires:         R-CRAN-tibble 
Requires:         R-CRAN-tidyr 
Requires:         R-CRAN-tidyxl 
Requires:         R-CRAN-xml2 
Requires:         R-CRAN-yaml 
Requires:         R-CRAN-zoo 

%description
Provides access to Brazilian real estate market data from multiple
official sources: the Central Bank of Brazil (BCB)
<https://www.bcb.gov.br/>, the Brazilian Association of Real Estate
Developers (ABRAINC) <https://abrainc.org.br/>, the Brazilian Association
of Real Estate Credit and Savings Entities (ABECIP)
<https://www.abecip.org.br/>, the Getulio Vargas Foundation (FGV)
<https://portalibre.fgv.br/>, and the Bank for International Settlements
(BIS) <https://www.bis.org/>, as well as Brazil's Federal Revenue Service
<https://www.gov.br/receitafederal/pt-br/>, the Brazilian Institute of
Geography and Statistics (IBGE) <https://www.ibge.gov.br/>, the Ministry
of Cities <https://www.gov.br/cidades/pt-br/>, the National Treasury
<https://www.tesourotransparente.gov.br/>, and the National Cement
Industry Union (SNIC) <https://snic.org.br/>.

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
