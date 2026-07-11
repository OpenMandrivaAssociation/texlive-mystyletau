%global tl_name mystyletau
%global tl_revision 78620

Name:		texlive-%{tl_name}
Epoch:		1
Version:	2.0
Release:	%{tl_revision}.1
Summary:	Custom Tau glyphs for topology using vector fonts
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/fonts/mystyletau
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/mystyletau.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/mystyletau.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides two unique graphical variants of the Tau symbol:
\vtau and \atau. These symbols were designed in Inkscape and converted
into a TrueType font to ensure perfect scaling and color support. The
package requires LuaLaTeX or XeLaTeX.

