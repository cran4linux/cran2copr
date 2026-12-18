%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  LEWIS
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Consistent DAG Selection for Bayesian Causal Discovery

License:          GPL-2
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildRequires:    R-CRAN-dcov 
BuildRequires:    R-graphics 
BuildRequires:    R-CRAN-huge 
BuildRequires:    R-CRAN-MASS 
BuildRequires:    R-CRAN-Rcpp 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-CRAN-dcov 
Requires:         R-graphics 
Requires:         R-CRAN-huge 
Requires:         R-CRAN-MASS 
Requires:         R-CRAN-Rcpp 
Requires:         R-stats 
Requires:         R-utils 

%description
Learns a directed acyclic graph (DAG) from observational data that follow
a linear structural equation model. Each error may be Gaussian or a
Gaussian scale mixture. The method needs neither the error distributions
nor the identities of the nodes with non-Gaussian errors. The method,
called LEWIS (Laplace Error Working model for Inference and Selection of
DAG), uses a Laplace working likelihood at every node, a complexity prior
on the graph and a Laplace approximation of the marginal likelihood. Under
mild conditions, the posterior probability of the distribution equivalence
class of the true DAG tends to one as the sample size grows. DAGs are
sampled with a Metropolis-Hastings algorithm. The draws are summarized by
a point estimate of the distribution equivalence class, a credible ball
and posterior probabilities of edges and of non-Gaussian errors. The point
estimate is a restricted partially directed acyclic graph. The package
includes gene expression data of the androgen-receptor program in prostate
cancer from The Cancer Genome Atlas.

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
