%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  LUCIDus
%global packver   3.3.1
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          3.3.1
Release:          1%{?dist}%{?buildtag}
Summary:          LUCID with Multiple Omics Data

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 3.6.0
Requires:         R-core >= 3.6.0
BuildArch:        noarch
BuildRequires:    R-CRAN-mclust 
BuildRequires:    R-CRAN-nnet 
BuildRequires:    R-CRAN-boot 
BuildRequires:    R-CRAN-jsonlite 
BuildRequires:    R-CRAN-networkD3 
BuildRequires:    R-parallel 
BuildRequires:    R-CRAN-progress 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
BuildRequires:    R-CRAN-glasso 
BuildRequires:    R-CRAN-glmnet 
BuildRequires:    R-CRAN-ggplot2 
BuildRequires:    R-grDevices 
Requires:         R-CRAN-mclust 
Requires:         R-CRAN-nnet 
Requires:         R-CRAN-boot 
Requires:         R-CRAN-jsonlite 
Requires:         R-CRAN-networkD3 
Requires:         R-parallel 
Requires:         R-CRAN-progress 
Requires:         R-stats 
Requires:         R-utils 
Requires:         R-CRAN-glasso 
Requires:         R-CRAN-glmnet 
Requires:         R-CRAN-ggplot2 
Requires:         R-grDevices 

%description
Implements Latent Unknown Clustering Integrating Multi-omics Data (LUCID;
Peng et al. (2019) <doi:10.1093/bioinformatics/btz667>), which estimates
latent clusters jointly from exposures, multi-omics data and a health
outcome, with early, parallel (intermediate) or serial (late) integration
of the omics layers. Provides model fitting; model selection over the
number of clusters and over lasso-type penalties that select exposures and
omics features, with refitting on the selected features; estimation with
sporadic and list-wise missing omics data; prediction and g-computation of
exposure effects; bootstrap confidence intervals whose replicates are
aligned to the fitted model's cluster labels, with cluster-stability
diagnostics; parallel computation of tuning grids and bootstrap replicates
on all platforms; and summary and plot methods for every model type. The
multi-omics framework is described in Zhao et al. (2024)
<doi:10.32614/RJ-2024-012> and the missing-data extension in Zhao et al.
(2024) <doi:10.1093/bioadv/vbae123>.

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
