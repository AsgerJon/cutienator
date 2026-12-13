"""
TestIntegrate20261212Other7 tests what group "other7" of the integration
of 2026-12-12 changed in the dev tooling: NumberExpert and FlagsExpert
give no reference back from a Cute++ class (finding 93), and
RitualFileExpert writes Qt's text of a header file no Qt installs, of a
part Qt builds as a QML plugin alone (QtWaylandCompositorQtShell), in
the place of the line that would pull it in. Each runs an expert on a
generator made for the test, with no readings, no tree and no compiler;
the header folder is a made-up one pointing into Qt's source.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import shutil
import sys
import tempfile
from typing import TYPE_CHECKING
from unittest import TestCase, mock

#  The repository, and its 'bin', where the tooling lives, beside 'src'.
REPOSITORY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIN = os.path.join(REPOSITORY, 'bin')
if BIN not in sys.path:
  sys.path.insert(0, BIN)

from dev_tooling import HeaderReader  # noqa: E402
from dev_tooling.ritual_experts import (  # noqa: E402
  FlagsExpert, NumberExpert, RitualFileExpert)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Tuple

#  Qt 6.12.0's source, as the repository keeps it.
_SOURCE = os.path.join(
  REPOSITORY, 'tmp', 'keep', 'qt_source', 'everywhere',
  'qt-everywhere-src-6.12.0')
_QTSHELL = os.path.join(
  _SOURCE, 'qtwayland', 'src', 'imports', 'compositor-extensions',
  'qtshell')
_WLSHELL = os.path.join(
  _SOURCE, 'qtwayland', 'src', 'imports', 'compositor-extensions',
  'wlshell')
_PART = 'QtWaylandCompositorQtShell'


class _Generator:
  """A generator knowing the flags enum 'Qt::WindowType'."""

  def _getTypeTables(self) -> Dict[str, Any]:
    """Gives the tables."""
    return dict(enums=frozenset({'Qt::WindowType'}),
                enumTypes={'Qt::WindowType': ('int', 'int')},
                aliases=dict(), classes=frozenset(),
                copyable=frozenset())

  def _followAliases(self, cppType: str) -> str:
    """Follows no second name."""
    return cppType


class _HeaderFolder:
  """A header folder made for the test: QtWaylandCompositorQtShell and
  QtWaylandCompositorWLShell where Qt's source has them, and a made
  folder holding pointers to the header files of QtShell, as
  'HeaderFolder.make' lays them out."""

  def __init__(self, made: str) -> None:
    """Keeps the made folder."""
    self.made = made
    self.folders = {
      _PART: _QTSHELL, 'QtWaylandCompositorWLShell': _WLSHELL}

  def getPartNames(self) -> Tuple[str, ...]:
    """Gives the two parts."""
    return (*self.folders,)

  def getPartFolder(self, partName: str) -> str:
    """Gives the folder of a part in Qt's source."""
    return self.folders[partName]

  def getFolder(self) -> str:
    """Gives the made folder."""
    return self.made


class TestReferenceGivenBack(TestCase):
  """Finding 93: NumberExpert and FlagsExpert, as ValueExpert and
  EnumExpert since the same day, give no reference back."""

  def test_number_by_reference_is_refused(self) -> None:
    """A function giving 'const int &' cannot give one made for the
    call; one giving 'int' can."""
    expert = NumberExpert()
    giving = dict(kind='number', word='int')
    self.assertIsNone(expert.handBack('const int &', giving))
    self.assertEqual(expert.handBack('int', giving),
                     ('int', ('int', 'number', ''), 'cuteGiven'))
    self.assertEqual(expert.handBack('const int', giving)[0], 'int')

  def test_flags_by_reference_is_refused(self) -> None:
    """A function giving 'const QFlags<Qt::WindowType> &' cannot give
    one made for the call; one giving it by value can."""
    expert = FlagsExpert()
    expert.__ritual_generator__ = _Generator()
    flags = 'QFlags<Qt::WindowType>'
    giving = expert.findPassing(flags, flags)
    self.assertIsNone(expert.handBack('const %s &' % flags, giving))
    self.assertEqual(
        expert.handBack(flags, giving),
        ('int', ('int', 'flags', 'Qt::WindowType'),
         'QFlags<Qt::WindowType>::fromInt(cuteGiven)'))


class TestHeaderNoQtInstalls(TestCase):
  """The QtShell road, its RitualGenerator half: RitualFileExpert writes
  Qt's text of a header file of a part Qt builds as a QML plugin alone
  in the place of the line pulling it in."""

  def setUp(self) -> None:
    """A made header folder pointing at QtShell's header files, and no
    part asked yet."""
    if not os.path.isdir(_QTSHELL):
      self.skipTest('Qt 6.12.0 source is not at %s' % _QTSHELL)
    self.made = tempfile.mkdtemp()
    self.addCleanup(shutil.rmtree, self.made)
    folder = os.path.join(self.made, _PART)
    os.makedirs(folder)
    for name in ('qwaylandqtshell.h', 'qwaylandqtshellchrome.h'):
      os.symlink(os.path.join(_QTSHELL, name), os.path.join(folder, name))
    patches = (
      mock.patch.object(HeaderReader, 'getHeaderFolder',
                        return_value=_HeaderFolder(self.made)),
      mock.patch.object(RitualFileExpert, '__plugin_alone__', dict()),
    )
    for patcher in patches:
      patcher.start()
      self.addCleanup(patcher.stop)
    self.expert = RitualFileExpert()

  def test_a_part_qt_builds_as_a_qml_plugin_alone(self) -> None:
    """QtShell's module is a QML module whose plugin is the module
    itself; WLShell's has a plugin of its own; a part of no folder is
    none."""
    self.assertIs(RitualFileExpert._isPluginAlone(_PART), True)
    self.assertIs(
        RitualFileExpert._isPluginAlone('QtWaylandCompositorWLShell'),
        False)
    self.assertIs(RitualFileExpert._isPluginAlone('QtCore'), False)
    self.assertEqual(RitualFileExpert.__plugin_alone__, {
      _PART: True, 'QtWaylandCompositorWLShell': False, 'QtCore': False})

  def test_the_text_in_the_place_of_the_line(self) -> None:
    """Qt's text, out of the common header, in the place of the line;
    every other line as it is; a file given once."""
    line = '#include <%s/qwaylandqtshell.h>' % _PART
    other = '#include <QtWaylandCompositor/qwaylandcompositor.h>'
    written = self.expert._writeUninstalled([other, line, line, other])
    with open(os.path.join(_QTSHELL, 'qwaylandqtshell.h')) as file:
      text = file.read().rstrip('\n').split('\n')
    start = RitualFileExpert.__not_common_start__
    end = RitualFileExpert.__not_common_end__
    self.assertEqual(written[0], other)
    self.assertEqual(written[1], start)
    self.assertNotIn(line, written)
    at = written.index(text[0])
    self.assertEqual(written[at:at + len(text)], text)
    self.assertEqual(written[at + len(text) + 1], end)
    self.assertEqual(written[at + len(text) + 2:], [other])
    self.assertEqual(written.count(start), 1)
    self.assertIn('class Q_WAYLANDCOMPOSITOR_EXPORT QWaylandQtShell '
                  ': public QWaylandCompositorExtensionTemplate'
                  '<QWaylandQtShell>', written)
    self.assertIn('#include <QtWaylandCompositor/QWaylandSurface>',
                  written)

  def test_a_file_kept_apart_is_refused(self) -> None:
    """A header file Qt keeps apart, of such a part, is never pulled
    in: Qt's public API alone."""
    for name in ('private/qwaylandqtshell_p.h', 'qwaylandqtshell_p.h'):
      with self.subTest(name=name):
        with self.assertRaises(LookupError):
          self.expert._writeUninstalled(
              ['#include <%s/%s>' % (_PART, name)])

  def test_a_file_the_header_folder_lacks(self) -> None:
    """A line naming a file the header folder does not have fails."""
    with self.assertRaises(FileNotFoundError):
      self.expert._writeUninstalled(['#include <%s/qnone.h>' % _PART])

  def test_lines_of_other_parts_stay(self) -> None:
    """Lines of other parts, and lines of no header file, stay."""
    lines = ['#include <QtWaylandCompositorWLShell/qwaylandwlshell.h>',
             '#include <QtCore/qobject.h>', '#if QT_CONFIG(foo)',
             '#endif']
    self.assertEqual(self.expert._writeUninstalled(lines), lines)
