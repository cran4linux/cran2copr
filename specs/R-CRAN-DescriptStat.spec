%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  DescriptStat
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Descriptive Statistics, Line Plots and Correlation Plots

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-ggplot2 >= 3.4.0
BuildRequires:    R-CRAN-cowplot >= 1.1.0
BuildRequires:    R-CRAN-patchwork >= 1.1.0
BuildRequires:    R-CRAN-dplyr >= 1.0.0
BuildRequires:    R-CRAN-fBasics 
BuildRequires:    R-grDevices 
BuildRequires:    R-grid 
BuildRequires:    R-CRAN-kableExtra 
BuildRequires:    R-CRAN-knitr 
BuildRequires:    R-CRAN-scales 
BuildRequires:    R-stats 
BuildRequires:    R-tools 
BuildRequires:    R-CRAN-tseries 
BuildRequires:    R-utils 
Requires:         R-CRAN-ggplot2 >= 3.4.0
Requires:         R-CRAN-cowplot >= 1.1.0
Requires:         R-CRAN-patchwork >= 1.1.0
Requires:         R-CRAN-dplyr >= 1.0.0
Requires:         R-CRAN-fBasics 
Requires:         R-grDevices 
Requires:         R-grid 
Requires:         R-CRAN-kableExtra 
Requires:         R-CRAN-knitr 
Requires:         R-CRAN-scales 
Requires:         R-stats 
Requires:         R-tools 
Requires:         R-CRAN-tseries 
Requires:         R-utils 

%description
Descriptive statistics are often carried out piecemeal: basic statistics
such as the mean, median, standard deviation and variance are computed
separately, and autocorrelation, normality and stationarity tests are then
run with different packages, after which the researcher must check their
statistical significance by hand. One call to DescriptStat() returns a
single publication-ready table of descriptive statistics together with the
Jarque-Bera (1987) <doi:10.2307/1403192> normality test, the Ljung-Box
(1978) <doi:10.1093/biomet/65.2.297> autocorrelation test and the
Augmented Dickey-Fuller test of Said and Dickey (1984)
<doi:10.1093/biomet/71.3.599>, with significance stars attached
automatically. LinePlot() draws publication-quality stacked or overlaid
line plots of returns and prices with shaded event periods, and
CorrelationPlot() draws Pearson, Spearman or Kendall correlation heatmaps
whose triangles can show colours, numbers or scatter plots. Example S&P
500 price and return datasets are included, and a vignette explains the
application of the package step by step.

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
