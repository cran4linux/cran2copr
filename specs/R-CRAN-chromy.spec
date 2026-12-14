%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  chromy
%global packver   0.2.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.2.1
Release:          1%{?dist}%{?buildtag}
Summary:          Chromy's Sequential Sampling with Probability Minimum Replacement

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.2
Requires:         R-core >= 4.2
BuildRequires:    R-CRAN-cli 
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-stats 
BuildRequires:    R-CRAN-tibble 
Requires:         R-CRAN-cli 
Requires:         R-CRAN-rlang 
Requires:         R-stats 
Requires:         R-CRAN-tibble 

%description
Selection of survey samples by Chromy's method of sequential random
sampling with probability minimum replacement, the procedure behind
METHOD=PPS_SEQ of the SURVEYSELECT procedure in 'SAS': each unit's
realised number of selections differs from its expected number by less
than one, and the sample size is always exact. With it, the apparatus the
method is used with in practice: hierarchical serpentine sorting of the
frame for implicit stratification; a maximal size measure over several
auxiliary variables; the allocation that equalises anticipated
coefficients of variation across variables; expected hits with certainty
units resolved by iteration or, under minimum replacement, units selected
more than once; and the multiplicity estimator with the
successive-difference variance. The computational engine is the 'Rust'
crate 'chromy-core'. The methods follow Chromy (1979)
<http://www.asasrms.org/Proceedings/papers/1979_081.pdf> and Chauvet and
Le Gleut (2021) <doi:10.48550/arXiv.1912.10896> for the selection, and
Folsom, Potter and Williams (1987)
<http://www.asasrms.org/Proceedings/papers/1987_141.pdf> for the composite
size measure.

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
