%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  ADPF
%global packver   0.0.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.0.1
Release:          1%{?dist}%{?buildtag}
Summary:          Use Least Squares Polynomial Regression and Statistical Testing to Improve Savitzky-Golay

License:          GPL-3
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.2.4
Requires:         R-core >= 3.2.4
BuildArch:        noarch
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-stats 
Requires:         R-utils 

%description
This function takes a vector or matrix of data and smooths the data with
an improved Savitzky Golay transform. The Savitzky-Golay method for data
smoothing and differentiation calculates convolution weights using Gram
polynomials that exactly reproduce the results of least-squares polynomial
regression. Use of the Savitzky-Golay method requires specification of
both filter length and polynomial degree to calculate convolution weights.
For maximum smoothing of statistical noise in data, polynomials with low
degrees are desirable, while a high polynomial degree is necessary for
accurate reproduction of peaks in the data. Extension of the least-squares
regression formalism with statistical testing of additional terms of
polynomial degree to a heuristically chosen minimum for each data window
leads to an adaptive-degree polynomial filter (ADPF). Based on noise
reduction for data that consist of pure noise and on signal reproduction
for data that is purely signal, ADPF performed nearly as well as the
optimally chosen fixed-degree Savitzky-Golay filter and outperformed
sub-optimally chosen Savitzky-Golay filters. For synthetic data consisting
of noise and signal, ADPF outperformed both optimally chosen and
sub-optimally chosen fixed-degree Savitzky-Golay filters. See Barak, P.
(1995) <doi:10.1021/ac00113a006> for more information.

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
