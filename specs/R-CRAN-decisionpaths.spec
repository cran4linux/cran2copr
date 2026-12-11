%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  decisionpaths
%global packver   0.4.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.4.0
Release:          1%{?dist}%{?buildtag}
Summary:          Audit Treatment Initiation, Persistence, and Interruption in Longitudinal Health Data

License:          MIT + file LICENSE
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-CRAN-cli >= 3.0.0
BuildRequires:    R-CRAN-tibble >= 3.0.0
BuildRequires:    R-CRAN-rlang >= 0.4.0
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-CRAN-cli >= 3.0.0
Requires:         R-CRAN-tibble >= 3.0.0
Requires:         R-CRAN-rlang >= 0.4.0
Requires:         R-stats 
Requires:         R-utils 

%description
Tools for describing who receives a treatment, when they start, how long
they stay on it, and how these patterns differ across patient groups, from
person-period data in electronic health records, claims, registries,
cohorts, and trials. Treatment episodes with start and stop dates, and
optional grace periods, are converted to person-periods within each
patient's follow-up window. Each period is observed, missing, or not at
risk, so that loss to follow-up is never counted as non-treatment:
patients are classified as treated, never treated, or unknown, with bounds
on the share ever treated and on the share treated in each period. Between
the bounds, a tipping-point sensitivity analysis sets the odds of
treatment in unknown periods relative to known ones (Ratitch et al., 2013)
<doi:10.1002/pst.1549>, and inverse-probability weights correct the share
treated when recording depends on covariates (Robins et al., 1995)
<doi:10.1080/01621459.1995.10476493>. Provides per-patient descriptors,
the cumulative incidence of treatment initiation with staggered entry and
censoring (Kaplan and Meier, 1958) <doi:10.1080/01621459.1958.10501452> or
with competing events such as death (Aalen-Johansen), time to
discontinuation, a chance-corrected persistence index based on the
expected number of runs (Wald and Wolfowitz, 1940)
<doi:10.1214/aoms/1177731909> with a benchmark that also fixes the number
treated in each period, sampled by curveball trades (Strona et al., 2014)
<doi:10.1038/ncomms5114>, Shannon entropy of treatment paths (Shannon,
1948) <doi:10.1002/j.1538-7305.1948.tb01338.x>, and group comparisons with
standardized mean differences and cluster-bootstrap intervals.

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
