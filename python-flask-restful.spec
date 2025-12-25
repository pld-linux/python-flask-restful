#
# Conditional build:
%bcond_with	doc	# Sphinx documentation (_themes dir is missing in sdist)
%bcond_without	tests	# unit tests
%bcond_without	python2 # CPython 2.x module
%bcond_without	python3 # CPython 3.x module

Summary:	Simple framework for creating REST APIs
Summary(pl.UTF-8):	Prosty szkielet do tworzenia API REST-owych
Name:		python-flask-restful
Version:	0.3.10
Release:	1
License:	BSD
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/flask-restful/
Source0:	https://files.pythonhosted.org/packages/source/F/Flask-RESTful/Flask-RESTful-%{version}.tar.gz
# Source0-md5:	2a1f17e91c526a03bf721e178d8fce94
Patch0:		Flask-RESTful-encoding.patch
Patch1:		Flask-RESTful-pytz.patch
Patch2:		Flask-RESTful-mock.patch
Patch3:		Flask-RESTful-flask.patch
Patch4:		Flask-RESTful-pynose.patch
# https://github.com/flask-restful/flask-restful/pull/983
Patch5:		Flask-RESTful-werkzeug-json.patch
# https://github.com/flask-restful/flask-restful/pull/972
Patch6:		Flask-RESTful-flask-app.patch
URL:		https://pypi.org/project/Flask-RESTful/
%if %{with python2}
BuildRequires:	python-modules >= 1:2.7
BuildRequires:	python-setuptools
%if %{with tests}
BuildRequires:	python-aniso8601 >= 0.82
BuildRequires:	python-blinker
BuildRequires:	python-flask >= 0.8
BuildRequires:	python-mock >= 0.8
BuildRequires:	python-nose >= 1.1.2
BuildRequires:	python-pytz
BuildRequires:	python-six >= 1.3.0
%endif
%endif
%if %{with python3}
BuildRequires:	python3-modules >= 1:3.4
BuildRequires:	python3-setuptools
%if %{with tests}
BuildRequires:	python3-aniso8601 >= 0.82
BuildRequires:	python3-blinker
BuildRequires:	python3-flask >= 0.8
BuildRequires:	python3-pynose >= 1.1.2
BuildRequires:	python3-pytz
BuildRequires:	python3-six >= 1.3.0
%endif
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 1.714
%if %{with doc}
BuildRequires:	sphinx-pdg-3
%endif
Requires:	python-modules >= 1:2.7
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Flask-RESTful provides the building blocks for creating a great REST
API.

%description -l pl.UTF-8
Flask-RESTful dostarcza elementy do budowania dobrych API REST-owych.

%package -n python3-flask-restful
Summary:	Simple framework for creating REST APIs
Summary(pl.UTF-8):	Prosty szkielet do tworzenia API REST-owych
Group:		Libraries/Python
Requires:	python3-modules >= 1:3.4

%description -n python3-flask-restful
Flask-RESTful provides the building blocks for creating a great REST
API.

%description -n python3-flask-restful -l pl.UTF-8
Flask-RESTful dostarcza elementy do budowania dobrych API REST-owych.

%package apidocs
Summary:	API documentation for Python flask_restful module
Summary(pl.UTF-8):	Dokumentacja API modułu Pythona flask_restful
Group:		Documentation

%description apidocs
API documentation for Python flask_restful module.

%description apidocs -l pl.UTF-8
Dokumentacja API modułu Pythona flask_restful.

%prep
%setup -q -n Flask-RESTful-%{version}
%patch -P0 -p1
%patch -P1 -p1
%patch -P2 -p1
%patch -P3 -p1
%patch -P4 -p1
%patch -P5 -p1
%patch -P6 -p1

%build
%if %{with python2}
%py_build

%if %{with tests}
# test_api uses types.SimpleNamespace added in Python 3.3
PYTHONPATH=$(pwd) \
nosetests-%{py_ver} -w tests --ignore-files test_api.py
%endif
%endif

%if %{with python3}
%py3_build

%if %{with tests}
# some tests fail (not ready for Flask 3 yet)
PYTHONPATH=$(pwd) \
nosetests-%{py3_ver} -w tests \
	-e test_exception_header_forwarded \
	-e test_media_types_method \
	-e test_media_types_q \
	-e test_redirect
%endif
%endif

%if %{with doc}
%{__make} -C docs html \
	SPHINXBUILD=sphinx-build-3
%endif

%install
rm -rf $RPM_BUILD_ROOT

%if %{with python2}
%py_install

%py_postclean

install -d $RPM_BUILD_ROOT%{_examplesdir}/python-flask-restful-%{version}
cp -p examples/*.py $RPM_BUILD_ROOT%{_examplesdir}/python-flask-restful-%{version}
%endif

%if %{with python3}
%py3_install

install -d $RPM_BUILD_ROOT%{_examplesdir}/python3-flask-restful-%{version}
cp -p examples/*.py $RPM_BUILD_ROOT%{_examplesdir}/python3-flask-restful-%{version}
%endif

%clean
rm -rf $RPM_BUILD_ROOT

%if %{with python2}
%files
%defattr(644,root,root,755)
%doc AUTHORS.md LICENSE README.md
%{py_sitescriptdir}/flask_restful
%{py_sitescriptdir}/Flask_RESTful-%{version}-py*.egg-info
%{_examplesdir}/python-flask-restful-%{version}
%endif

%if %{with python3}
%files -n python3-flask-restful
%defattr(644,root,root,755)
%doc AUTHORS.md LICENSE README.md
%{py3_sitescriptdir}/flask_restful
%{py3_sitescriptdir}/Flask_RESTful-%{version}-py*.egg-info
%{_examplesdir}/python3-flask-restful-%{version}
%endif

%if %{with doc}
%files apidocs
%defattr(644,root,root,755)
%doc docs/_build/html/*
%endif
