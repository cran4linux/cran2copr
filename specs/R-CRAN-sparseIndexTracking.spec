%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  sparseIndexTracking
%global packver   0.1.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.1
Release:          1%{?dist}%{?buildtag}
Summary:          Design of Portfolio of Stocks to Track an Index

License:          GPL-3 | file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel
Requires:         R-core
BuildArch:        noarch

%description
Computation of sparse portfolios for financial index tracking, i.e., joint
selection of a subset of the assets that compose the index and computation
of their relative weights (capital allocation). The level of sparsity of
the portfolios, i.e., the number of selected assets, is controlled through
a regularization parameter. Different tracking measures are available,
namely, the empirical tracking error (ETE), downside risk (DR), Huber
empirical tracking error (HETE), and Huber downside risk (HDR). See
vignette for a detailed documentation and comparison, with several
illustrative examples. The package is based on the paper: K. Benidis, Y.
Feng, and D. P. Palomar, "Sparse Portfolios for High-Dimensional Financial
Index Tracking," IEEE Trans. on Signal Processing, vol. 66, no. 1, pp.
155-170, Jan. 2018. <doi:10.1109/TSP.2017.2762286>.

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
