Name:           clifton
Version:        0.3.0
Release:        %autorelease
Summary:        Retrieve SSH certificates for accessing remote computers.

License:        MIT
URL:            clifton.readthedocs.io
Source:        https://github.com/isambard-sc/clifton/releases/tag/%{version}

BuildRequires:  cargo rustc
# Requires:       

%description
Clifton is a tool for downloading your SSH certificates and manage the SSH connection aliases for services which use Conch.

%prep
%autosetup
%cargo_prep


%build
%cargo_build


%install
%make_install

%check
%cargo_test


%files
%license add-license-file-here
%doc add-docs-here



%changelog
* Tue Apr 14 2026 Phoebe Harris
- 
