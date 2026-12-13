"""
QWaylandQtShell stands in for the class 'QWaylandQtShell' of Qt, which has no
cute class yet.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositorQtShell/qwaylandqtshell.h, Qt 6.12.0. Changes made here
#  are lost, save '__doc__', written by hand on 2026-12-12 and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from ..cute import UnsupportedMeta


class QWaylandQtShell(metaclass=UnsupportedMeta):
  """
  Qt's class 'QWaylandQtShell' of QtWaylandCompositorQtShell: no Qt installs
  that part. Qt builds QtWaylandCompositorQtShell as a QML plugin alone
  (qt_internal_add_qml_module whose PLUGIN_TARGET is the part itself,
  qtwayland/src/imports/compositor-extensions/qtshell/CMakeLists.txt): a Qt
  has no header folder 'QtWaylandCompositorQtShell' and no
  'libQt6WaylandCompositorQtShell' to join a target file to, only the plugin
  'qml/QtWayland/Compositor/QtShell/libwaylandcompositorqtshellplugin.so', on
  Linux alone, as the Qt of macOS and Windows has no QtWayland. Qt documents
  it only as the C++ side of the QML type 'QtShell', which its
  QWaylandQtShellQuickExtension registers. Summon builds no target file of a
  part that is not installed, so cutienator ships no ritual file of the part,
  and the class has no cute class. The road: Summon finds such a part by its
  QML plugin in Qt's QML folder and joins the target file to it, which offers
  the functions of the class by name (Qt declares it
  Q_WAYLANDCOMPOSITOR_EXPORT), though, as a plugin, under no SONAME;
  RitualGenerator writes the ritual files of the four classes of the part,
  some 150 rituals, each carrying the text of Qt's 'qwaylandqtshell.h' in the
  place of its include, as no Qt installs it; and ClassGenerator then writes
  the cute class.
  """

  #  The class of Qt this class stands in for.
  __qt_class__ = 'QWaylandQtShell'
