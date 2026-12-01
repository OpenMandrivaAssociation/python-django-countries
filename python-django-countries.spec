Name:		python-django-countries
Version:	9.0.0
Release:	1
Summary:	Provides a country field for Django models.
License:	MIT
Group:		Development/Python
URL:		https://github.com/SmileyChris/django-countries/
Source0:	django_countries-9.0.0.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	python%{pyver}dist(uv-build)

%description
Provides a country field for Django models.

%prep
%setup -q -n django_countries-9.0.0

%files
%license LICENSE
%doc CHANGES.md README.md
%{python_sitelib}/django_countries
%{python_sitelib}/django_countries-9.0.0.dist-info
