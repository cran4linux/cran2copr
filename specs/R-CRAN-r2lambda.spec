%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  r2lambda
%global packver   0.3.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.3.0
Release:          1%{?dist}%{?buildtag}
Summary:          Deploy 'R' Scripts as AWS Lambda Functions

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-cli >= 3.4.0
BuildRequires:    R-CRAN-checkmate 
BuildRequires:    R-CRAN-glue 
BuildRequires:    R-CRAN-jsonlite 
BuildRequires:    R-CRAN-lambdr 
BuildRequires:    R-CRAN-logger 
BuildRequires:    R-CRAN-paws 
BuildRequires:    R-CRAN-rlang 
BuildRequires:    R-CRAN-sys 
BuildRequires:    R-CRAN-uuid 
Requires:         R-CRAN-cli >= 3.4.0
Requires:         R-CRAN-checkmate 
Requires:         R-CRAN-glue 
Requires:         R-CRAN-jsonlite 
Requires:         R-CRAN-lambdr 
Requires:         R-CRAN-logger 
Requires:         R-CRAN-paws 
Requires:         R-CRAN-rlang 
Requires:         R-CRAN-sys 
Requires:         R-CRAN-uuid 

%description
Build, test and deploy 'R' scripts as Amazon Web Services (AWS) Lambda
functions packaged in 'Docker' container images. Images are built and
tested locally, pushed to the AWS Elastic Container Registry, and deployed
with an execution role; deployed functions can be invoked, scheduled and
deleted from 'R'. Wraps functionality from the 'paws' and 'lambdr'
packages. See <https://aws.amazon.com/lambda/> for the AWS Lambda service.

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
