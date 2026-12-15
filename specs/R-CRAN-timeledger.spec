%global __brp_check_rpaths %{nil}
%global __requires_exclude ^libmpi
%global packname  timeledger
%global packver   0.1.0
%global rlibdir   /usr/local/lib/R/library

Name:             R-CRAN-%{packname}
Version:          0.1.0
Release:          1%{?dist}%{?buildtag}
Summary:          Auditable Time Accounting for Evaluating Continuous Event Detectors

License:          GPL (>= 3)
URL:              https://cran.r-project.org/package=%{packname}
Source0:          %{url}&version=%{packver}#/%{packname}_%{packver}.tar.gz


BuildRequires:    R-devel >= 4.1.0
Requires:         R-core >= 4.1.0
BuildArch:        noarch
BuildRequires:    R-graphics 
BuildRequires:    R-stats 
BuildRequires:    R-utils 
Requires:         R-graphics 
Requires:         R-stats 
Requires:         R-utils 

%description
Evaluates detectors of events in long continuous recordings, such as
atrial fibrillation monitors, when detectors cover different parts of a
recording, abstain, lose their input, or split one true event into several
alarms. All inputs are reduced to one table of disjoint half-open time
intervals per record that states the reference rhythm, whether input was
available, and what each detector answered. Every reported quantity
(answer coverage, sensitivity on answered time, full-period capture,
episode detection under a named matching rule, false-alarm burden and
event burden with bounds for incomplete predictions) is a sum over that
table, reported with its numerator, denominator and excluded time, and
traceable to the intervals behind it. Includes an exact one-to-one episode
matching rule, paired comparisons on own, shared and full time, a
subject-level cluster bootstrap, a base-R reader and writer for 'WFDB'
annotation files, and a compatibility mode that reproduces the atrial
fibrillation statistics of the 'WFDB' program 'epicmp' (Moody 2020,
<https://physionet.org/content/wfdb/10.7.0/>).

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
