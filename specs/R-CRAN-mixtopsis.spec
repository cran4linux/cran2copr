%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  mixtopsis
%global packver   0.0.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.0.1
Release:          1%{?dist}%{?buildtag}
Summary:          Mixed-Scale TOPSIS for Multi-Criteria Decision Making

License:          GPL (>= 2)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.5.0
Requires:         R-core >= 4.5.0
BuildArch:        noarch
BuildRequires:    R-CRAN-fmsb 
BuildRequires:    R-CRAN-factoextra 
BuildRequires:    R-CRAN-ggplot2 
BuildRequires:    R-CRAN-gplots 
Requires:         R-CRAN-fmsb 
Requires:         R-CRAN-factoextra 
Requires:         R-CRAN-ggplot2 
Requires:         R-CRAN-gplots 

%description
Ranks decision alternatives with an extension of the Technique for Order
of Preference by Similarity to Ideal Solution (TOPSIS, Hwang and Yoon
(1981) <doi:10.1007/978-3-642-48318-9>) that handles decision matrices
with mixed-scale criteria, namely numeric, ordinal and nominal variables.
Each criterion is declared as a benefit or a cost and receives a
user-defined weight.  Scale types can be supplied or inferred
automatically, and preferred levels of nominal criteria can be set by the
user or chosen from the most or least frequent level.  Distances of each
alternative to the positive ideal solution and to the negative ideal
solution are computed as weighted Gower dissimilarities (Gower (1971)
<doi:10.2307/2528823>), range-normalised for numeric and ordinal criteria
and simple matching for nominal criteria.  The closeness coefficient, the
final ranking and the contribution of each criterion to the score are
returned.  Further functions perform weight sensitivity analysis by
gradual or random modification of the initial weights, and visualise
results as heatmaps, pie, radar, dot and bar charts, or principal
component analysis (PCA) plots.  The method is described in Cebeci, Turan
and Cetin Tas (2026) <doi:10.3390/drones10110801>.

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
