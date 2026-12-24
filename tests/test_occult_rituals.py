"""
TestOccultRituals tests the rules of 'Rituals', which opens cutienator's
own shared objects and runs their rituals, against ritual files and a Qt
made up for each test.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import weakref
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

from cutienator.occult import (
  Linux, MacOS, RaisedElsewhere, Rituals, Summon, System, Windows)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional, Sequence

#  What 'Rituals' keeps on the class, each put back to nothing for a test.
_KEPT = dict(
  __ritual_sigils__=None, __ritual_parts__=None, __parts_first__=None,
  __ritual_files__=None,
  __qt_dependencies__=None,
  __kept_at_exit__=False, __qml_plugins__=None,
)
_FRESH = (
  '__kept_exceptions__',
  '__opened_targets__', '__missing_rituals__', '__left_out_rituals__',
  '__seen_parts__', '__kept_given__', '__given_threads__',
  '__bytes_keepers__', '__number_checks__',
)
#  The four rituals text crosses by.
_TEXT = (
  'ritual_ZN7QStringC1EPK5QCharx', 'ritual_ZNK7QString4sizeEv',
  'ritual_ZNK7QString9constDataEv', 'ritual_ZN7QStringD1Ev',
)
#  Those 'keepException' and '_takeKept' tell the loops by, and those of
#  'RaisedElsewhere'.
_LOOP = (
  'ritual_cute_raise_kept', 'ritual_cute_raise_goes',
  'ritual_cute_raise_elsewhere', 'ritual_cute_raise_heard_by',
  'ritual_cute_loops_here', 'ritual_cute_application_thread',
  'ritual_cute_thread_number', 'ritual_cute_thread_here',
  'ritual_cute_thread_is_made', 'ritual_cute_thread_is_pooled',
)
#  A small library of rituals, compiled by the tests that open one. On
#  Windows a library offers only what is marked to be exported.
_LIBRARY = """
#ifdef _WIN32
#  define RITUAL extern "C" __declspec(dllexport)
#else
#  define RITUAL extern "C"
#endif
RITUAL int ritual_cutie_plus(int x) { return x + 1; }
RITUAL double ritual_cutie_half(double x) { return x / 2; }
RITUAL const char *ritual_cutie_same(const char *x) { return x; }
"""


#  The tests marked with '_compiles' start 'clang++' for real. They run
#  where 'CUTIENATOR_TEST_COMPILES' is '1': on gcloud, and in a release
#  run on one machine of each system. Every other machine skips them,
#  so it compiles nothing.
_COMPILES = os.environ.get('CUTIENATOR_TEST_COMPILES', '') == '1'
_compiles = unittest.skipUnless(
    _COMPILES, "starts clang++: runs where CUTIENATOR_TEST_COMPILES=1")


class TestOccultRituals(BaseTest):
  """
  Tests each rule of 'Rituals' on a package and a Qt made up for the
  test.

  What to know before adding a test
  ---------------------------------

  - 'setUp' makes, in a temporary folder, a folder of ritual files that
    'getRitualFolder' gives, and a Qt that the answers of 'qmake6' in
    'Summon' name; 'System' is 'Linux'. Everything 'Rituals' keeps on
    the class starts empty, and is put back when the test ends, so the
    real package is not touched. '_ritual' writes a ritual file and its
    sigil file; '_qt' gives the made-up Qt a part.
  - A test that opens a target file compiles '_LIBRARY' with 'clang++'
    ('_compile', which '_opened' calls), so it is marked '_compiles';
    Qt's own files are empty there, so opening them is replaced.
  - The real package, its target files and Qt are tested by
    'TestOccultRitualsReal'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SET UP   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setUp(self) -> None:
    """A made-up package and Qt, and nothing kept."""
    super().setUp()
    self.root = tempfile.mkdtemp()
    self.addCleanup(shutil.rmtree, self.root)
    self.rituals = os.path.join(self.root, 'occult', 'rituals')
    os.makedirs(self.rituals)
    self.lib = os.path.join(self.root, 'qt', 'lib')
    self.include = os.path.join(self.root, 'qt', 'include')
    self.modules = os.path.join(self.root, 'qt', 'modules')
    self.qml = os.path.join(self.root, 'qt', 'qml')
    for folder in (self.lib, self.include, self.modules, self.qml):
      os.makedirs(folder)
    patches = [
      mock.patch.object(Rituals, 'getRitualFolder',
                        return_value=self.rituals),
      mock.patch.object(Summon, '__qt_shared_object_folder__', self.lib),
      mock.patch.object(Summon, '__qt_header_folder__', self.include),
      mock.patch.object(Summon, '__qt_module_folder__', self.modules),
      mock.patch.object(Rituals, '__qt_qml_folder__', self.qml),
      mock.patch.object(System, '__system_here__', Linux()),
      *(mock.patch.object(Rituals, name, value)
        for name, value in _KEPT.items()),
      *(mock.patch.object(Rituals, name, dict()) for name in _FRESH),
      mock.patch.object(Rituals, '__start_texts__', []),
      mock.patch.object(RaisedElsewhere, '__on_their_way__', dict()),
      mock.patch.object(RaisedElsewhere, '__hears_call__', None),
    ]
    for patcher in patches:
      patcher.start()
      self.addCleanup(patcher.stop)
    #  Run first, as cleanups run last to first: before the made-up
    #  folder goes, and while 'Rituals' still holds what it opened there.
    self.addCleanup(self._closeOpened)

  def _closeOpened(self) -> None:
    """Lets go of each made-up target file opened in the made-up folder,
    each once, on Windows, which deletes no library still loaded;
    elsewhere a loaded file goes. A target file of cutienator's own a
    test opened, as QtCore's, stays loaded."""
    if sys.platform != 'win32':
      return
    import _ctypes
    root = os.path.normcase(os.path.abspath(self.root))
    freed = set()
    for opened in Rituals.__opened_targets__.values():
      if not isinstance(opened, ctypes.CDLL):
        continue
      path = os.path.normcase(os.path.abspath(opened._name))
      if not path.startswith(root) or opened._handle in freed:
        continue
      freed.add(opened._handle)
      _ctypes.FreeLibrary(opened._handle)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _ritual(
      self,
      part: str,
      stem: str,
      sigils: Dict[str, Sequence[str]],
      first: Optional[Sequence[str]] = None,
      ending: str = '.cpp',
  ) -> str:
    """Writes a ritual file of a part and its sigil file, and gives the
    path of the ritual file."""
    folder = os.path.join(self.rituals, '%sRituals' % part)
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, stem + ending)
    with open(path, 'w', encoding='utf-8') as file:
      file.write('//  made up\n')
    written = dict(about=[], sigils={k: [*v] for k, v in sigils.items()})
    if first is not None:
      written['parts first'] = [*first]
    with open(os.path.join(folder, stem + '.json'), 'w') as file:
      json.dump(written, file)
    return path

  def _qt(self, part: str, kind: str = 'shared') -> None:
    """Gives the made-up Qt a part: its shared object, its static library
    with a '.prl' file saying so, or its headers alone."""
    linux = Linux()
    if kind == 'shared':
      open(os.path.join(self.lib, linux.getQtFileName(part)), 'w').close()
    elif kind == 'static':
      open(os.path.join(
          self.lib, linux.getQtStaticFileName(part)), 'w').close()
      with open(os.path.join(self.lib, linux.getQtPrlFileName(part)),
                'w') as file:
        file.write('QMAKE_PRL_CONFIG = static\n'
                   'QMAKE_PRL_LIBS = -lole32 -framework Metal -lm\n')
    os.makedirs(os.path.join(self.include, part), exist_ok=True)

  def _compile(self, part: str) -> str:
    """Compiles '_LIBRARY' into the target file of a part."""
    source = os.path.join(self.root, 'library.cpp')
    with open(source, 'w') as file:
      file.write(_LIBRARY)
    target = Rituals.getTargetFile(part)
    #  '-fPIC' is for Linux and macOS; the target of Windows refuses it.
    position = () if sys.platform == 'win32' else ('-fPIC',)
    subprocess.run(('clang++', '-shared', *position, '-o', target, source),
                   check=True)
    return target

  def _openable(self) -> None:
    """Has the opening of Qt's files do nothing, as they are empty."""
    patcher = mock.patch.object(Linux, 'prepareOpening')
    patcher.start()
    self.addCleanup(patcher.stop)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  FOLDERS AND FILES  # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_folder_of_a_part(self) -> None:
    """The ritual files of a part lie in a folder named after it."""
    self.assertEqual(Rituals.getPartFolder('QtCore'),
                     os.path.join(self.rituals, 'QtCoreRituals'))

  def test_the_ritual_files(self) -> None:
    """Every '.cpp' and '.mm' in a folder of rituals, in order; other
    files, and files of other folders, are passed by."""
    b = self._ritual('QtCore', 'q_b', {})
    a = self._ritual('QtCore', 'q_a', {})
    mm = self._ritual('QtCore', 'q_m__objc', {}, ending='.mm')
    g = self._ritual('QtGui', 'q_g', {})
    os.makedirs(os.path.join(self.rituals, 'Other'))
    open(os.path.join(self.rituals, 'Other', 'x.cpp'), 'w').close()
    open(os.path.join(self.rituals, 'QtCoreRituals', 'x.txt'), 'w').close()
    self.assertEqual(Rituals.getRitualFiles(), tuple(sorted((a, b, mm, g))))
    self.assertEqual(Rituals.getPartRitualFiles('QtCore'), (a, b, mm))
    self.assertEqual(Rituals.getPartRitualFiles('QtMissing'), ())

  def test_objective_c_is_compiled_on_macos_alone(self) -> None:
    """The '.mm' files are compiled where Objective-C++ is built."""
    cpp = self._ritual('QtCore', 'q_a', {})
    mm = self._ritual('QtCore', 'q_m__objc', {}, ending='.mm')
    self.assertEqual(Rituals.getPartCompiledFiles('QtCore'), (cpp,))
    with mock.patch.object(System, '__system_here__', MacOS()):
      self.assertEqual(Rituals.getPartCompiledFiles('QtCore'), (cpp, mm))

  def test_the_part_of_a_ritual_file(self) -> None:
    """The part of a ritual file is the name of its folder."""
    self.assertEqual(Rituals._getPartOf('/r/QtGuiRituals/q_a.cpp'), 'QtGui')

  def test_the_target_file_of_a_part(self) -> None:
    """The target file lies beside the folder of rituals; a part that is
    no 'str' is refused."""
    self.assertEqual(Rituals.getTargetFile('QtCore'), os.path.join(
        self.root, 'occult', 'libcutienator_QtCore.so'))
    with self.assertRaises(TypeException):
      Rituals.getTargetFile(None)

  def test_the_parts_of_the_rituals(self) -> None:
    """A part is each folder 'Qt*Rituals'; a file of that name is no
    part."""
    self._ritual('QtGui', 'q_a', {})
    self._ritual('QtCore', 'q_a', {})
    open(os.path.join(self.rituals, 'QtFakeRituals'), 'w').close()
    self.assertEqual(Rituals.getRitualParts(), ('QtCore', 'QtGui'))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE PARTS QT HAS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _parts(self) -> None:
    """Five parts with ritual files: a shared one, a static one, one of
    headers alone, one with neither, and one more shared."""
    for part in ('QtCore', 'QtAx', 'QtHeads', 'QtGone', 'QtGui'):
      self._ritual(part, 'q_a', {})
    self._qt('QtCore')
    self._qt('QtAx', 'static')
    self._qt('QtHeads', 'headers')
    self._qt('QtGui')

  def test_the_parts_installed(self) -> None:
    """A part is installed when its shared object, its static library or
    its headers are there; the built parts are those of them, and their
    ritual files and target files."""
    self._parts()
    installed = ('QtAx', 'QtCore', 'QtGui', 'QtHeads')
    self.assertEqual(Rituals.getInstalledParts(), installed)
    self.assertEqual(Rituals.getBuiltParts(), installed)
    self.assertEqual(
        [Rituals._getPartOf(f) for f in Rituals.getBuiltRitualFiles()],
        [*installed])
    self.assertEqual(Rituals.getTargetFiles(), tuple(
        Rituals.getTargetFile(part) for part in installed))

  def test_the_parts_installed_without_headers(self) -> None:
    """When Qt's header folder cannot be asked for, only parts with a
    file are installed."""
    self._parts()
    with mock.patch.object(Summon, '__qt_header_folder__', None), \
        mock.patch.object(Summon, '_run', side_effect=FileNotFoundError):
      self.assertEqual(
          Rituals.getInstalledParts(), ('QtAx', 'QtCore', 'QtGui'))

  def test_the_files_of_qt(self) -> None:
    """The file of a part is its shared object, else its static library,
    else none; the shared objects are those of the parts that have one."""
    self._parts()
    self.assertEqual(Rituals._findQtFile('QtCore'),
                     os.path.join(self.lib, 'libQt6Core.so.6'))
    self.assertEqual(Rituals._findQtFile('QtAx'),
                     os.path.join(self.lib, 'libQt6Ax.a'))
    self.assertIsNone(Rituals._findQtFile('QtHeads'))
    self.assertEqual(Rituals.getQtSharedObjects(), (
        os.path.join(self.lib, 'libQt6Ax.a'),
        os.path.join(self.lib, 'libQt6Core.so.6'),
        os.path.join(self.lib, 'libQt6Gui.so.6')))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE ORDER OF THE PARTS   # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_reading_the_modules_of_qt(self) -> None:
    """Each part needs the parts its modules and their private modules
    need, nearest first, without itself; a module with no name is
    passed through, and lines of another shape passed by."""
    with open(os.path.join(self.modules, 'qt_lib_alpha.pri'), 'w') as f:
      f.write('\n'.join((
          'QT.alpha.VERSION = 6.12.0',
          'QT.alpha.name = QtAlpha',
          'QT.alpha.depends = core gamma',
          'QT.alpha_private.name = QtAlpha',
          'QT.alpha_private.run_depends = beta alpha',
          'QT_MODULES += alpha',
          'QT.alpha.x.y = z',
          'QX.alpha.name = Nothing',
      )))
    with open(os.path.join(self.modules, 'qt_lib_core.pri'), 'w') as f:
      f.write('QT.core.name = QtCore\n')
    with open(os.path.join(self.modules, 'qt_lib_gamma.pri'), 'w') as f:
      f.write('QT.gamma.name = QtGamma\nQT.gamma.depends = core\n')
    with open(os.path.join(self.modules, 'beta.txt'), 'w') as f:
      f.write('QT.beta.name = QtBeta\n')
    self.assertEqual(Rituals.readQtModules(self.modules), dict(
        QtAlpha=('QtCore', 'QtGamma'), QtCore=(), QtGamma=('QtCore',)))

  def test_the_dependencies_are_read_once(self) -> None:
    """The modules are read at the first question, and kept."""
    with open(os.path.join(self.modules, 'qt_lib_gui.pri'), 'w') as f:
      f.write('QT.gui.name = QtGui\nQT.gui.depends = core\n'
              'QT.core.name = QtCore\n')
    self.assertEqual(Rituals.getQtDependencies('QtGui'), ('QtCore',))
    with mock.patch.object(Rituals, 'readQtModules') as read:
      self.assertEqual(Rituals.getQtDependencies('QtMissing'), ())
    read.assert_not_called()

  def _ordered(self) -> None:
    """A part QtAlpha that sees QtBeta and QtEps first and needs QtGamma
    by Qt's modules; QtDelta and QtEps are static, QtZeta has headers
    alone."""
    self._ritual('QtAlpha', 'q_a', {}, first=('QtBeta', 'QtEps'))
    for part in ('QtBeta', 'QtGamma', 'QtDelta', 'QtEps', 'QtZeta'):
      self._ritual(part, 'q_a', {})
    for part in ('QtAlpha', 'QtBeta', 'QtGamma'):
      self._qt(part)
    self._qt('QtDelta', 'static')
    self._qt('QtEps', 'static')
    self._qt('QtZeta', 'headers')
    with open(os.path.join(self.modules, 'qt_lib_alpha.pri'), 'w') as f:
      f.write('QT.alpha.name = QtAlpha\nQT.alpha.depends = gamma\n'
              'QT.gamma.name = QtGamma\n')

  def test_the_order_a_part_sees_the_parts_in(self) -> None:
    """Itself, the parts its sigil files name first, then every other
    part installed."""
    self._ordered()
    self.assertEqual(Rituals.getPartsFirst('QtAlpha'), ('QtBeta', 'QtEps'))
    self.assertEqual(Rituals.getPartOrder('QtAlpha'), (
        'QtAlpha', 'QtBeta', 'QtEps', 'QtDelta', 'QtGamma', 'QtZeta'))

  def test_the_parts_a_target_file_is_joined_to(self) -> None:
    """Every part in its order with a file, but a static library it
    does not need."""
    self._ordered()
    self.assertEqual(Rituals.getJoinedParts('QtAlpha'),
                     ('QtAlpha', 'QtBeta', 'QtEps', 'QtGamma'))
    self.assertEqual(Rituals.getPartSharedObjects('QtAlpha'), (
        os.path.join(self.lib, 'libQt6Alpha.so.6'),
        os.path.join(self.lib, 'libQt6Beta.so.6'),
        os.path.join(self.lib, 'libQt6Eps.a'),
        os.path.join(self.lib, 'libQt6Gamma.so.6')))

  def test_what_a_static_library_needs_beside_it(self) -> None:
    """The words of each static library joined, each once, but each
    '-framework' with the framework after it."""
    self._ordered()
    with open(os.path.join(self.lib, 'libQt6Beta.prl'), 'w') as file:
      file.write('QMAKE_PRL_CONFIG = static\n'
                 'QMAKE_PRL_LIBS = -lm -framework Metal -framework Foo\n')
    self.assertEqual(Rituals.getPartStaticDependencies('QtAlpha'), (
        '-lm', '-framework', 'Metal', '-framework', 'Foo', '-lole32',
        '-framework', 'Metal'))

  def test_what_a_part_takes_from_outside_qt(self) -> None:
    """The libraries outside Qt of the part's shared object and of each
    part it needs, each once, in that order; a static part and one this
    machine lacks give none."""
    self._ordered()
    with open(os.path.join(self.modules, 'qt_lib_alpha.pri'), 'w') as f:
      f.write('QT.alpha.name = QtAlpha\n'
              'QT.alpha.depends = gamma eps zeta\n'
              'QT.gamma.name = QtGamma\nQT.eps.name = QtEps\n'
              'QT.zeta.name = QtZeta\n')
    outside = {
        'libQt6Alpha.so.6': ('/l/libicuuc.so.78', '/l/libzstd.so.1'),
        'libQt6Gamma.so.6': ('/l/libzstd.so.1', '/l/libbrotlidec.so.1'),
    }
    with mock.patch.object(
        Linux, 'readOutsideLibraries',
        side_effect=lambda f: outside[os.path.basename(f)]) as read:
      self.assertEqual(Rituals.getPartOutsideLibraries('QtAlpha'), (
          '/l/libicuuc.so.78', '/l/libzstd.so.1', '/l/libbrotlidec.so.1'))
    self.assertEqual(read.call_args_list, [
        mock.call(os.path.join(self.lib, 'libQt6Alpha.so.6')),
        mock.call(os.path.join(self.lib, 'libQt6Gamma.so.6'))])

  def _plugin(self, module: str, target: str, plugin: str,
              optional: bool = True) -> str:
    """Gives the made-up Qt a QML module in the folder 'module' of its
    QML folder, whose 'qmldir' names 'target' after 'linktarget' and
    the plugin 'plugin', with the plugin's file; gives its path."""
    folder = os.path.join(self.qml, *module.split('/'))
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, 'qmldir'), 'w') as file:
      file.write('module %s\n' % module.replace('/', '.'))
      if target:
        file.write('linktarget Qt6::%s\n' % target)
      file.write('%splugin %s\n' % ('optional ' if optional else '',
                                     plugin))
      file.write('classname %sPlugin\n' % target)
    path = os.path.join(folder, 'lib%s.so' % plugin)
    open(path, 'w').close()
    return path

  def test_a_part_qt_builds_as_a_qml_plugin_alone(self) -> None:
    """A part Qt builds as a QML plugin alone, as QtWaylandCompositorQtShell,
    is installed where its plugin is in Qt's QML folder, as its
    'qmldir' names the part and the plugin; it is no shared object to
    join by its path, and its target file is joined to the plugin by
    its file name and folder, with the parts it needs as ever."""
    plugin = self._plugin(
        'QtWayland/Compositor/CuteShell', 'CuteShell', 'cuteshellplugin')
    #  A module naming a part that has a shared object: that is joined.
    self._plugin('QtCore/Qml', 'Core', 'coreplugin', optional=False)
    self._ritual('QtCuteShell', 'q_cute_shell', dict(ritual_a=['nothing']))
    self._ritual('QtCore', 'q_one', dict(ritual_one=['nothing']))
    self._qt('QtCore')
    self.assertEqual(Rituals.getInstalledParts(), ('QtCore', 'QtCuteShell'))
    self.assertEqual(Rituals._findQmlPlugin('QtCuteShell'), plugin)
    self.assertIsNone(Rituals._findQmlPlugin('QtCore'))
    self.assertIsNone(Rituals._findQtFile('QtCuteShell'))
    self.assertEqual(Rituals.getJoinedParts('QtCuteShell'), ('QtCore',))
    self.assertEqual(Rituals.getPartSharedObjects('QtCuteShell'), (
        os.path.join(self.lib, 'libQt6Core.so.6'),))
    folder = os.path.dirname(plugin)
    words = ('-L%s' % folder, '-l:libcuteshellplugin.so',
             '-Wl,-rpath,%s' % folder)
    self.assertEqual(Rituals.getPartPluginWords('QtCuteShell'), words)
    self.assertEqual(Rituals.getPartPluginWords('QtCore'), ())
    with mock.patch.object(Linux, 'readOutsideLibraries',
                           return_value=('/l/libwayland-server.so.0',)):
      build = Rituals.createPartSummon('QtCuteShell')
    self.assertEqual(build.getStaticDependencies(), words)
    self.assertEqual(build.getQtSharedObjects(), (
        os.path.join(self.lib, 'libQt6Core.so.6'),))
    self.assertEqual(
        build.getOutsideLibraries(), ('/l/libwayland-server.so.0',))
    self.assertEqual(Rituals.getBuiltParts(), ('QtCore', 'QtCuteShell'))

  def test_the_qml_plugins_are_read_once(self) -> None:
    """Every 'qmldir' of Qt's QML folder is read at the first call and
    what is found kept; a 'qmldir' with no 'linktarget', or whose plugin
    file is not there, gives no part."""
    self._plugin('QtCute/Shell', 'CuteShell', 'cuteshellplugin')
    os.remove(self._plugin('QtCute/Gone', 'CuteGone', 'cutegoneplugin'))
    self._plugin('QtCute/Nameless', '', 'cutenamelessplugin')
    with mock.patch.object(
        Linux, 'getQmlPluginFileName',
        wraps=Linux().getQmlPluginFileName) as named:
      self.assertIsNotNone(Rituals._findQmlPlugin('QtCuteShell'))
      self.assertIsNone(Rituals._findQmlPlugin('QtCuteGone'))
      self.assertIsNone(Rituals._findQmlPlugin('QtCuteNameless'))
    self.assertEqual(named.call_count, 2)
    self.assertEqual(sorted(Rituals.__qml_plugins__), ['QtCuteShell'])

  def test_no_qml_plugin_parts_but_on_linux(self) -> None:
    """On macOS and Windows no part counts as a QML plugin alone: no Qt
    there has QtWayland, and 'System' says nothing of QML plugins."""
    self._plugin('QtCute/Shell', 'CuteShell', 'cuteshellplugin')
    for system in (MacOS(), Windows()):
      with self.subTest(system=system), mock.patch.object(
          System, '__system_here__', system):
        self.assertIsNone(Rituals._findQmlPlugin('QtCuteShell'))
    self.assertIsNone(Rituals.__qml_plugins__)

  def test_the_qml_folder_of_qt(self) -> None:
    """'qmake6' says where Qt keeps its QML modules; where it is not
    there, the folder 'qml' beside Qt's shared objects is taken."""
    with mock.patch.object(Rituals, '__qt_qml_folder__', None), \
        mock.patch.object(Summon, '_run', return_value='/q/qml\n') as run:
      self.assertEqual(Rituals.getQtQmlFolder(), '/q/qml')
      self.assertEqual(Rituals.getQtQmlFolder(), '/q/qml')
    run.assert_called_once_with('qmake6', '-query', 'QT_INSTALL_QML')
    with mock.patch.object(Rituals, '__qt_qml_folder__', None), \
        mock.patch.object(Summon, '_run', side_effect=FileNotFoundError):
      self.assertEqual(Rituals.getQtQmlFolder(), os.path.join(
          os.path.dirname(self.lib), 'qml'))

  def test_the_plugin_is_opened_first(self) -> None:
    """The QML plugin of a part Qt builds as one alone is opened before
    its target file, as the Qt shared objects are: the target file names
    it by its file name alone."""
    plugin = self._plugin(
        'QtWayland/Compositor/CuteShell', 'CuteShell', 'cuteshellplugin')
    self._ritual('QtCuteShell', 'q_cute_shell', dict(ritual_a=['nothing']))
    open(Rituals.getTargetFile('QtCuteShell'), 'w').close()

    class Opened(Exception):
      """Raised in the place of opening, with what was to be opened."""

    def refuse(*files: str) -> None:
      """Says what was to be opened, and opens nothing."""
      raise Opened(files)

    with mock.patch.object(Linux, 'prepareOpening', side_effect=refuse):
      with self.assertRaises(Opened) as caught:
        Rituals.getOpened('QtCuteShell')
    self.assertEqual(caught.exception.args[0], (plugin,))

  def test_the_parts_a_build_looks_in(self) -> None:
    """Itself, the parts it sees first, the parts it needs, then every
    part of Qt's header folder."""
    self._ordered()
    os.makedirs(os.path.join(self.include, 'QtOnlyHeaders'))
    self.assertEqual(Rituals.getPartComponents('QtAlpha'), (
        'QtAlpha', 'QtBeta', 'QtEps', 'QtGamma', 'QtDelta', 'QtOnlyHeaders',
        'QtZeta'))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE SIGILS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_sigils_of_a_part(self) -> None:
    """Each ritual's sigil as a 'tuple', by part; the sigil file of each
    ritual file beside it."""
    a = self._ritual('QtCore', 'q_a', dict(ritual_a=['int', 'address']))
    self._ritual('QtCore', 'q_b', dict(ritual_b=['nothing']))
    self.assertEqual(Rituals.getSigils('QtCore'), dict(
        ritual_a=('int', 'address'), ritual_b=('nothing',)))
    self.assertEqual(Rituals.getSigilFiles()[0],
                     os.path.splitext(a)[0] + '.json')

  def test_a_ritual_two_parts_list(self) -> None:
    """A ritual two parts list is of both; one listed by none is of no
    part; every name is given once."""
    self._ritual('QtCharts', 'q_bar', dict(ritual_bar=['nothing']))
    self._ritual('QtGraphs', 'q_bar', dict(ritual_bar=['nothing'],
                                           ritual_own=['int']))
    self.assertEqual(Rituals.getPartsOf('ritual_bar'),
                     ('QtCharts', 'QtGraphs'))
    self.assertEqual(Rituals.getPartsOf('ritual_gone'), ())
    self.assertEqual(sorted(Rituals.getRitualNames()),
                     ['ritual_bar', 'ritual_own'])

  def test_the_names_and_parts_read_when_first_asked(self) -> None:
    """Asking for the parts of a ritual or every name reads the sigil
    files first, once."""
    self._ritual('QtCore', 'q_a', dict(ritual_a=['nothing']))
    self.assertEqual(Rituals.getRitualNames(), ('ritual_a',))
    with mock.patch.object(Rituals, '__ritual_parts__', None):
      self.assertEqual(Rituals.getPartsOf('ritual_a'), ('QtCore',))

  def test_the_ritual_file_of_a_ritual(self) -> None:
    """The ritual file beside the sigil file listing a ritual, the sigil
    files read when first asked; one listed by none raises."""
    a = self._ritual('QtCore', 'q_a', dict(ritual_a=['nothing']))
    self.assertEqual(Rituals.getRitualFileOf('QtCore', 'ritual_a'), a)
    self.assertEqual(Rituals.getRitualFileOf('QtCore', 'ritual_a'), a)
    with self.assertRaises(LookupError) as caught:
      Rituals.getRitualFileOf('QtCore', 'ritual_gone')
    self.assertIn("QtCore list no ritual named 'ritual_gone'",
                  str(caught.exception))

  def test_a_part_with_no_folder(self) -> None:
    """Asking for the sigils of a part with no folder raises."""
    self._ritual('QtCore', 'q_a', {})
    with self.assertRaises(LookupError) as caught:
      Rituals.getSigils('QtMissing')
    self.assertIn("'QtMissing'", str(caught.exception))

  def test_sigils_never_read_do_not_loop(self) -> None:
    """When reading leaves no sigils, asking raises, not loops."""
    with mock.patch.object(Rituals, '_createSigils'):
      with self.assertRaises(RecursionError):
        Rituals.getSigils('QtCore')

  def test_a_ritual_file_without_sigil_file(self) -> None:
    """A ritual file alone says nothing of its rituals, and is refused."""
    path = self._ritual('QtCore', 'q_alone', {})
    os.remove(os.path.splitext(path)[0] + '.json')
    with self.assertRaises(FileNotFoundError) as caught:
      Rituals.getSigils('QtCore')
    self.assertIn('q_alone.json', str(caught.exception))

  def test_a_word_of_no_sigil(self) -> None:
    """A sigil may hold the words 'Rituals' knows, and no other."""
    self._ritual('QtCore', 'q_a', dict(ritual_a=['int', 'pointer']))
    with self.assertRaises(ValueError) as caught:
      Rituals.getSigils('QtCore')
    self.assertIn("'pointer'", str(caught.exception))

  def test_a_ritual_listed_twice_in_a_part(self) -> None:
    """Two sigil files of one part listing one ritual are refused."""
    self._ritual('QtCore', 'q_a', dict(ritual_twice=['nothing']))
    self._ritual('QtCore', 'q_b', dict(ritual_twice=['nothing']))
    with self.assertRaises(ValueError) as caught:
      Rituals.getSigils('QtCore')
    self.assertIn("'ritual_twice'", str(caught.exception))

  def test_two_orders_of_one_part(self) -> None:
    """Sigil files of one part saying two orders of the parts are
    refused; one saying nothing sees no part first."""
    self._ritual('QtGraphs', 'q_a', {}, first=('QtGui',))
    self._ritual('QtGraphs', 'q_b', {}, first=('QtQuick',))
    with self.assertRaises(ValueError) as caught:
      Rituals.getSigils('QtGraphs')
    self.assertIn("'parts first'", str(caught.exception))

  def test_a_part_that_says_nothing_first(self) -> None:
    """A part whose sigil files name no part first sees none, and an
    empty folder of rituals sees none either."""
    self._ritual('QtCore', 'q_a', {})
    os.makedirs(os.path.join(self.rituals, 'QtEmptyRituals'))
    self.assertEqual(Rituals.getPartsFirst('QtCore'), ())
    self.assertEqual(Rituals.getPartsFirst('QtEmpty'), ())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STALE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_compiles
  def test_stale_until_every_target_file_is_newer(self) -> None:
    """Stale while a built part has no target file, or one older than a
    ritual file it compiles; else not; nothing built is not stale."""
    self.assertIs(Rituals.isStale(), False)
    ritual = self._ritual('QtCore', 'q_a', {})
    self._qt('QtCore')
    self.assertIs(Rituals.isStale(), True)
    target = Rituals.getTargetFile('QtCore')
    open(target, 'w').close()
    earlier = time.time() - 100
    os.utime(ritual, (earlier, earlier))
    self.assertIs(Rituals.isStale(), False)
    later = time.time() + 100
    os.utime(ritual, (later, later))
    self.assertIs(Rituals.isStale(), True)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPENING  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _opened(self) -> None:
    """A part QtCute whose target file offers two of its three rituals,
    and a QtCore with the rituals of text and the loop."""
    self._ritual('QtCute', 'q_a', dict(
        ritual_cutie_plus=['int', 'int'],
        ritual_cutie_half=['double', 'double'],
        ritual_cutie_same=['chars', 'chars'],
        ritual_cutie_gone=['nothing']))
    self._ritual('QtCore', 'q_string', {
        name: ['nothing'] for name in (*_TEXT, *_LOOP)})
    self._qt('QtCute')
    self._qt('QtCore')
    self._compile('QtCute')
    self._openable()

  @_compiles
  def test_opening_a_target_file(self) -> None:
    """Each ritual offered is readied by its sigil; one not offered is
    missing; the Qt files of the part are opened first, once."""
    self._opened()
    opened = Rituals.getOpened('QtCute')
    self.assertIs(Rituals.getOpened('QtCute'), opened)
    self.assertEqual(opened.ritual_cutie_plus.restype, ctypes.c_int)
    self.assertEqual(opened.ritual_cutie_half.argtypes, [ctypes.c_double])
    self.assertEqual(Rituals.getMissing('QtCute'),
                     frozenset({'ritual_cutie_gone'}))
    Linux.prepareOpening.assert_called_once_with(
        os.path.join(self.lib, 'libQt6Cute.so.6'))

  def test_the_missing_of_a_part_not_installed(self) -> None:
    """Every ritual of a part not installed is missing, and nothing is
    opened."""
    self._ritual('QtFar', 'q_a', dict(ritual_far=['nothing']))
    self.assertEqual(Rituals.getMissing('QtFar'), frozenset({'ritual_far'}))
    self.assertEqual(Rituals.__opened_targets__, {})

  def test_opening_a_part_not_installed(self) -> None:
    """A part this Qt lacks has nothing to open."""
    self._ritual('QtFar', 'q_a', dict(ritual_far=['nothing']))
    with self.assertRaises(LookupError) as caught:
      Rituals.getOpened('QtFar')
    self.assertIn('QtFar is not installed', str(caught.exception))

  def test_opening_a_part_not_built(self) -> None:
    """A part installed whose target file is not there says to summon."""
    self._ritual('QtCute', 'q_a', dict(ritual_a=['nothing']))
    self._qt('QtCute')
    with self.assertRaises(FileNotFoundError) as caught:
      Rituals.getOpened('QtCute')
    self.assertIn('Rituals.summon()', str(caught.exception))

  def _refused(self, needed: bytes) -> str:
    """A part QtCute whose target file the system refuses: bytes that
    are no shared object, holding a name a target file needs, as one
    built against a version of Qt needs Qt's version tag of it."""
    self._ritual('QtCute', 'q_a', dict(ritual_a=['nothing']))
    self._qt('QtCute')
    self._openable()
    target = Rituals.getTargetFile('QtCute')
    with open(target, 'wb') as file:
      file.write(b'no shared object, needing ' + needed)
    return target

  def test_a_target_file_built_against_a_later_qt(self) -> None:
    """A target file built against a later version of Qt than this
    machine runs is refused with both versions named, and how to build
    it again; the system's words are kept as the cause. The version is
    read from Qt's version tag, as Linux, macOS and Windows name it."""
    for needed in (b'qt_version_tag\x00Qt_6.12\x00',
                   b'_qt_version_tag_6_12', b'__imp_qt_version_tag_6_12'):
      with self.subTest(needed=needed):
        target = self._refused(needed)
        with mock.patch.object(Rituals, '_findRunningQtVersion',
                               return_value='6.11.2'):
          with self.assertRaises(OSError) as caught:
            Rituals.getOpened('QtCute')
        said = str(caught.exception)
        for words in (target, 'against Qt 6.12,', 'runs Qt 6.11.2',
                      'check_summon.py REPORT_FILE QtCute'):
          self.assertIn(words, said)
        self.assertIsInstance(caught.exception.__cause__, OSError)

  def test_a_target_file_built_against_this_qt_or_an_earlier(self) -> None:
    """A target file built against the very Qt this machine runs, or an
    earlier one, which a later Qt opens, and refused all the same, is
    refused in the system's own words."""
    for running in ('6.12.1', '6.12.0', '6.13.0', '7.0.0'):
      with self.subTest(running=running):
        self._refused(b'qt_version_tag\x00Qt_6.12\x00')
        with mock.patch.object(Rituals, '_findRunningQtVersion',
                               return_value=running):
          with self.assertRaises(OSError) as caught:
            Rituals.getOpened('QtCute')
        self.assertNotIn('was built against', str(caught.exception))
        self.assertIsNone(caught.exception.__cause__)

  def test_a_target_file_that_names_no_version(self) -> None:
    """A target file needing no version tag of Qt says nothing of a
    version, and the Qt here is not asked. The private names of a
    version, which no target file built on Qt's public API needs, and
    the names of Qt's other versions of names are no tag."""
    for needed in (b'_ZN7QObjectC2EPS_', b'QtPrivate_6_12_0',
                   b'Qt_6 Qt_6_PRIVATE_API'):
      with self.subTest(needed=needed):
        self._refused(needed)
        with mock.patch.object(Rituals, '_findRunningQtVersion') as asked:
          with self.assertRaises(OSError) as caught:
            Rituals.getOpened('QtCute')
        asked.assert_not_called()
        self.assertNotIn('was built against', str(caught.exception))

  def test_the_version_a_target_file_was_built_against(self) -> None:
    """Qt's version tag gives the first two numbers of the version, on
    every system; and those of a Qt running are compared by number."""
    target = os.path.join(self.root, 'tagged')
    for written, version in ((b'..Qt_6.12..', '6.12'),
                             (b'..qt_version_tag_6_9..', '6.9'),
                             (b'..Qt_6_PRIVATE_API..', None),
                             (b'..QtPrivate_6_12_0..', None)):
      with self.subTest(written=written):
        with open(target, 'wb') as file:
          file.write(written)
        self.assertEqual(Rituals._findBuiltQtVersion(target), version)
    for running, built, older in (('6.11.2', '6.12', True),
                                  ('5.15.2', '6.0', True),
                                  ('6.12.0', '6.12', False),
                                  ('6.13.1', '6.12', False),
                                  ('six', '6.12', False)):
      with self.subTest(running=running, built=built):
        self.assertIs(Rituals._isOlderQt(running, built), older)

  def test_the_version_of_the_qt_here(self) -> None:
    """The Qt here says its version by 'qVersion' of its QtCore; there is
    none to ask where QtCore is missing, cannot be opened, or has no
    'qVersion'."""
    self.assertIsNone(Rituals._findRunningQtVersion())
    self._qt('QtCore')
    self.assertIsNone(Rituals._findRunningQtVersion())
    qtCore = mock.Mock()
    qtCore.qVersion.return_value = b'6.12.1'
    with mock.patch.object(ctypes, 'CDLL', return_value=qtCore) as opening:
      self.assertEqual(Rituals._findRunningQtVersion(), '6.12.1')
    opening.assert_called_once_with(
        os.path.join(self.lib, 'libQt6Core.so.6'))
    self.assertEqual(qtCore.qVersion.restype, ctypes.c_char_p)
    self.assertEqual(qtCore.qVersion.argtypes, [])
    with mock.patch.object(ctypes, 'CDLL', return_value=mock.Mock(spec=[])):
      self.assertIsNone(Rituals._findRunningQtVersion())

  def test_the_version_of_the_qt_here_on_windows(self) -> None:
    """On Windows the file the linker is handed is no DLL: the DLL of
    QtCore, beside Qt's programs, is asked."""
    programs = os.path.join(self.root, 'qt', 'bin')
    open(os.path.join(self.lib, 'Qt6Core.lib'), 'w').close()
    qtCore = mock.Mock()
    qtCore.qVersion.return_value = b'6.12.1'
    with mock.patch.object(System, '__system_here__', Windows()), \
        mock.patch.object(Summon, '__qt_program_folder__', programs), \
        mock.patch.object(ctypes, 'CDLL', return_value=qtCore) as opening:
      self.assertEqual(Rituals._findRunningQtVersion(), '6.12.1')
    opening.assert_called_once_with(os.path.join(programs, 'Qt6Core.dll'))

  def test_the_version_of_the_qt_here_when_qmake_fails(self) -> None:
    """On Windows, when 'qmake6', asked where Qt's programs lie, is
    missing or fails, there is no QtCore to ask, and the refusal of a
    target file is raised as the system said it."""
    open(os.path.join(self.lib, 'Qt6Core.lib'), 'w').close()
    for failure in (RuntimeError('qmake6 said no'),
                    FileNotFoundError('qmake6')):
      with self.subTest(failure=failure):
        with mock.patch.object(System, '__system_here__', Windows()), \
            mock.patch.object(Summon, 'getQtProgramFolder',
                              side_effect=failure), \
            mock.patch.object(ctypes, 'CDLL') as opening:
          self.assertIsNone(Rituals._findRunningQtVersion())
        opening.assert_not_called()

  def test_opening_that_leaves_nothing_does_not_loop(self) -> None:
    """When opening leaves nothing open, asking raises, not loops."""
    with mock.patch.object(Rituals, '_createOpened'):
      with self.assertRaises(RecursionError):
        Rituals.getOpened('QtCore')

  def test_text_needs_the_rituals_of_qstring(self) -> None:
    """A part with rituals of text needs QtCore to list the four rituals
    text crosses by; one with no text needs nothing."""
    self._ritual('QtCute', 'q_a', dict(ritual_t=['text', 'address']))
    self._ritual('QtPlain', 'q_a', dict(ritual_p=['int']))
    self._ritual('QtCore', 'q_string', {_TEXT[0]: ['address']})
    Rituals._checkTextRituals('QtPlain')
    with self.assertRaises(LookupError) as caught:
      Rituals._checkTextRituals('QtCute')
    self.assertIn("'%s'" % _TEXT[1], str(caught.exception))

  @_compiles
  def test_qtcore_must_offer_the_rituals_of_text(self) -> None:
    """A target file of QtCore not offering a ritual of text is refused
    when opened."""
    self._ritual('QtCore', 'q_string', {
        name: ['nothing'] for name in (*_TEXT, 'ritual_cutie_plus')})
    self._qt('QtCore')
    self._compile('QtCore')
    self._openable()
    with self.assertRaises(LookupError) as caught:
      Rituals.getOpened('QtCore')
    self.assertIn("'%s'" % _TEXT[0], str(caught.exception))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CALLING  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_compiles
  def test_calling_a_ritual(self) -> None:
    """A ritual runs from its part."""
    self._opened()
    self.assertEqual(
        Rituals.callFrom('QtCute', 'ritual_cutie_plus', 41), 42)
    self.assertEqual(
        Rituals.callFrom('QtCute', 'ritual_cutie_half', 5.0), 2.5)

  @_compiles
  def test_text_as_c_has_it(self) -> None:
    """Text as C has it goes in as 'bytes', and comes back as the address
    of its first character, which reads the bytes, zero bytes and all;
    no address comes back as None."""
    self._opened()
    opened = Rituals.getOpened('QtCute')
    self.assertEqual(opened.ritual_cutie_same.restype, ctypes.c_void_p)
    self.assertEqual(opened.ritual_cutie_same.argtypes, [ctypes.c_char_p])
    given = b'a\x00b'
    address = Rituals.callFrom('QtCute', 'ritual_cutie_same', given)
    self.assertIsInstance(address, int)
    self.assertEqual(ctypes.string_at(address, 3), given)
    self.assertIsNone(Rituals.callFrom('QtCute', 'ritual_cutie_same', None))

  @_compiles
  def test_a_ritual_compiled_out_here(self) -> None:
    """A ritual the target file does not offer, with no reason left
    out, stands under Qt's own '#if' and raises when called."""
    self._opened()
    with self.assertRaises(NotImplementedError) as caught:
      Rituals.callFrom('QtCute', 'ritual_cutie_gone')
    self.assertIn("Qt's own '#if' lines", str(caught.exception))

  @_compiles
  def test_a_ritual_of_a_stale_target_file(self) -> None:
    """A ritual the target file does not offer, whose ritual file
    changed after the target file was built, asks for a summon."""
    self._opened()
    target = Rituals.getTargetFile('QtCute')
    later = os.path.getmtime(target) + 60
    for ritualFile in Rituals.getPartRitualFiles('QtCute'):
      os.utime(ritualFile, (later, later))
    with self.assertRaises(NotImplementedError) as caught:
      Rituals.callFrom('QtCute', 'ritual_cutie_gone')
    said = str(caught.exception)
    self.assertIn('built before its ritual file', said)
    self.assertIn('Rituals.summon()', said)

  @_compiles
  def test_a_ritual_left_out_here(self) -> None:
    """A ritual 'summon' left out raises with the function and why."""
    self._opened()
    leftOut = Summon.getLeftOutFileOf(Rituals.getTargetFile('QtCute'))
    with open(leftOut, 'w') as file:
      json.dump({'ritual files': {'QtCuteRituals/q_a.cpp': dict(leftOut={
          'ritual_cutie_gone': ['void gone()', 'the linker refused it']})}},
          file)
    with self.assertRaises(NotImplementedError) as caught:
      Rituals.callFrom('QtCute', 'ritual_cutie_gone')
    said = str(caught.exception)
    self.assertIn("'void gone()' cannot be called", said)
    self.assertIn('the linker refused it', said)
    self.assertEqual(Rituals.getLeftOut('QtCute'), {
        'ritual_cutie_gone': ('void gone()', 'the linker refused it')})

  def test_a_ritual_of_a_part_not_installed(self) -> None:
    """A ritual of a part this Qt lacks raises when called."""
    self._ritual('QtFar', 'q_a', dict(ritual_far=['nothing']))
    with self.assertRaises(NotImplementedError) as caught:
      Rituals.callFrom('QtFar', 'ritual_far')
    self.assertIn('QtFar, which is not installed', str(caught.exception))

  def test_a_ritual_of_a_part_not_built(self) -> None:
    """A ritual of a part whose target file is not there raises when
    called, with the reason its placeholder gives, or saying to
    summon."""
    self._ritual('QtCute', 'q_a', dict(ritual_a=['nothing']))
    self._qt('QtCute')
    with self.assertRaises(NotImplementedError) as caught:
      Rituals.callFrom('QtCute', 'ritual_a')
    self.assertIn('has not been summoned here', str(caught.exception))
    Summon.writeNotBuilt(
        Summon.getLeftOutFileOf(Rituals.getTargetFile('QtCute')),
        'Qt has no QtCuteCore here')
    with self.assertRaises(NotImplementedError) as caught:
      Rituals.callFrom('QtCute', 'ritual_a')
    self.assertIn('Qt has no QtCuteCore here', str(caught.exception))

  def _numbered(self) -> Any:
    """A part QtCute with a ritual taking whole numbers of each kind,
    as if its target file were open, and gives the stand-in ritual."""
    self._ritual('QtCute', 'q_n', dict(ritual_n=[
        'int', 'int', 'unsigned short', 'long long', 'unsigned long long',
        'address', 'double', 'bool']))
    self._qt('QtCute')
    opened = mock.Mock()
    opened.ritual_n.return_value = 3
    Rituals.__opened_targets__['QtCute'] = opened
    Rituals.__missing_rituals__['QtCute'] = frozenset()
    return opened.ritual_n

  def test_whole_numbers_that_fit(self) -> None:
    """A whole number is handed on where the bits C++ keeps it in hold
    it: with a sign or without for a word with a sign, as 'int' also
    stands for the bits of an enum whose numbers have no sign; from 0 on
    for a word without. Addresses, numbers of C with a point and truth
    values are left to 'ctypes'."""
    ritual = self._numbered()
    for args in ((-2 ** 31, 0, -2 ** 63, 0, 2 ** 70, 2.0 ** 70, 2 ** 70),
                 (2 ** 32 - 1, 2 ** 16 - 1, 2 ** 64 - 1, 2 ** 64 - 1, None,
                  -1.5, -1),
                 (True, False, 5, 7, 0, 0, 0)):
      with self.subTest(args=args):
        self.assertEqual(Rituals.callFrom('QtCute', 'ritual_n', *args), 3)
        ritual.assert_called_with(*args)

  def test_whole_numbers_that_do_not_fit(self) -> None:
    """A whole number the bits of its place cannot hold is refused before
    the ritual runs, naming the ritual, the place and the bounds, where
    'ctypes' would cut it down without a word."""
    ritual = self._numbered()
    for args, place in (((2 ** 32 + 7, 0, 0, 0), 1),
                        ((-2 ** 31 - 1, 0, 0, 0), 1),
                        ((0, 2 ** 16, 0, 0), 2),
                        ((0, -1, 0, 0), 2),
                        ((0, 0, 2 ** 64, 0), 3),
                        ((0, 0, 0, -1), 4)):
      with self.subTest(args=args):
        with self.assertRaises(OverflowError) as caught:
          Rituals.callFrom('QtCute', 'ritual_n', *args)
        said = str(caught.exception)
        self.assertIn("'ritual_n'", said)
        self.assertIn('argument %d' % place, said)
        self.assertIn('handed %d' % args[place - 1], said)
    ritual.assert_not_called()

  def test_the_bounds_of_whole_numbers(self) -> None:
    """Each word of a whole number has the bounds of its bits on this
    system, read with a sign or without for a word with a sign."""
    bounds = Rituals._getWholeBounds()
    self.assertEqual(set(bounds), set(Rituals.__whole_words__))
    self.assertEqual(bounds['int'], (-2 ** 31, 2 ** 32 - 1))
    self.assertEqual(bounds['unsigned int'], (0, 2 ** 32 - 1))
    self.assertEqual(bounds['signed char'], (-128, 255))
    self.assertEqual(bounds['unsigned char'], (0, 255))
    size = 8 * ctypes.sizeof(ctypes.c_size_t)
    self.assertEqual(bounds['size_t'], (0, 2 ** size - 1))
    size = 8 * ctypes.sizeof(ctypes.c_long)
    self.assertEqual(bounds['long'], (-2 ** (size - 1), 2 ** size - 1))
    self.assertIs(Rituals._getWholeBounds(), bounds)

  def test_the_places_of_whole_numbers_worked_out_once(self) -> None:
    """The places a ritual takes whole numbers in, with their bounds, are
    worked out from its sigil at its first call and kept under its part
    and its name; each later call looks them up alone."""
    self._numbered()
    bounds = Rituals._getWholeBounds()
    working = mock.patch.object(
        Rituals, '_createNumberChecks',
        wraps=Rituals._createNumberChecks).start()
    self.addCleanup(mock.patch.stopall)
    for _ in range(3):
      Rituals.callFrom('QtCute', 'ritual_n', 1, 2, 3, 4)
    working.assert_called_once()
    words = ('int', 'unsigned short', 'long long', 'unsigned long long')
    self.assertEqual(
        Rituals.__number_checks__[('QtCute', 'ritual_n')],
        tuple((index, word, *bounds[word])
              for index, word in enumerate(words)))
    with self.assertRaises(OverflowError):
      Rituals.callFrom('QtCute', 'ritual_n', 1, 2, 3, -4)
    working.assert_called_once()

  def test_a_ritual_taking_no_whole_number_checks_none(self) -> None:
    """A ritual whose sigil takes no whole number keeps no place to
    check, and no number check runs at its calls."""
    self._ritual('QtCute', 'q_p', dict(ritual_p=[
        'int', 'address', 'double', 'bool']))
    self._qt('QtCute')
    opened = mock.Mock()
    opened.ritual_p.return_value = 5
    Rituals.__opened_targets__['QtCute'] = opened
    Rituals.__missing_rituals__['QtCute'] = frozenset()
    checking = mock.patch.object(Rituals, '_checkNumbers').start()
    self.addCleanup(mock.patch.stopall)
    for _ in range(2):
      self.assertEqual(
          Rituals.callFrom('QtCute', 'ritual_p', 2 ** 70, 1.5, True), 5)
    checking.assert_not_called()
    self.assertEqual(Rituals.__number_checks__[('QtCute', 'ritual_p')], ())

  @_compiles
  def test_a_ritual_raises_what_was_kept(self) -> None:
    """An exception kept while a ritual ran is raised once it is back."""
    self._opened()
    problem = KeyError('kept')
    Rituals.__kept_exceptions__[threading.get_ident()] = [
        problem, None]
    with self.assertRaises(KeyError) as caught:
      Rituals.callFrom('QtCute', 'ritual_cutie_plus', 1)
    self.assertIs(caught.exception, problem)
    self.assertIs(Rituals.hasKeptException(), False)

  def test_a_ritual_a_finalizer_calls_leaves_what_was_kept(self) -> None:
    """A ritual a 'weakref.finalize' calls, as the delete ritual of a cute
    object that goes, leaves the exception kept: Python would only print
    it there, and drop it. The next ritual called raises it, once."""
    self._ritual('QtCute', 'q_f', dict(
        ritual_drop=['nothing', 'address'], ritual_p=['int', 'int']))
    self._qt('QtCute')
    opened = mock.Mock()
    opened.ritual_drop.return_value = None
    opened.ritual_p.return_value = 5
    Rituals.__opened_targets__['QtCute'] = opened
    Rituals.__missing_rituals__['QtCute'] = frozenset()
    problem = KeyError('kept')
    Rituals.__kept_exceptions__[threading.get_ident()] = [
        problem, None]

    class Going:
      """A cute object that goes, its finalizer calling a ritual."""

    going = Going()
    finalizer = weakref.finalize(
        going, Rituals.callFrom, 'QtCute', 'ritual_drop', 7)
    del going
    self.assertIs(finalizer.alive, False)
    opened.ritual_drop.assert_called_once_with(7)
    self.assertIs(Rituals.hasKeptException(), True)
    with self.assertRaises(KeyError) as caught:
      Rituals.callFrom('QtCute', 'ritual_p', 1)
    self.assertIs(caught.exception, problem)
    self.assertIs(Rituals.hasKeptException(), False)
    self.assertEqual(Rituals.callFrom('QtCute', 'ritual_p', 1), 5)

  def test_sigils_read_again_drop_the_number_checks(self) -> None:
    """The number checks are worked out from the sigils: when the sigil
    files are read again, those worked out before are dropped, and each
    is worked out again at its next call."""
    self._numbered()
    Rituals.callFrom('QtCute', 'ritual_n', 1, 2, 3, 4)
    self.assertIn(('QtCute', 'ritual_n'), Rituals.__number_checks__)
    Rituals._createSigils()
    self.assertEqual(Rituals.__number_checks__, {})
    Rituals.callFrom('QtCute', 'ritual_n', 1, 2, 3, 4)
    self.assertIn(('QtCute', 'ritual_n'), Rituals.__number_checks__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHICH PART RUNS A RITUAL   # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _shared(self) -> None:
    """A ritual of QtCharts and of QtGraphs, QtGraphsWidgets seeing
    QtGraphs first, QtDataVis seeing neither."""
    for part in ('QtCharts', 'QtGraphs'):
      self._ritual(part, 'q_bar', dict(ritual_bar=['nothing']))
    self._ritual('QtGraphsWidgets', 'q_w', {}, first=('QtGraphs',))
    self._ritual('QtDataVis', 'q_d', {})
    self._ritual('QtCore', 'q_one', dict(ritual_one=['nothing']))
    for part in ('QtCharts', 'QtGraphs', 'QtGraphsWidgets', 'QtCore'):
      self._qt(part)

  def test_a_ritual_of_one_part(self) -> None:
    """A ritual one part lists is of that part, from anywhere."""
    self._shared()
    self.assertEqual(Rituals._findPart('ritual_one', None), 'QtCore')
    self.assertEqual(Rituals._findPart('ritual_one', 'QtGraphs'), 'QtCore')

  def test_a_ritual_of_no_part(self) -> None:
    """A ritual no part lists is a gap: NotImplementedError, naming it,
    from anywhere."""
    self._shared()
    for seenFrom in (None, 'QtGraphs'):
      with self.subTest(seenFrom=seenFrom):
        with self.assertRaises(NotImplementedError) as caught:
          Rituals._findPart('ritual_gone', seenFrom)
        said = str(caught.exception)
        self.assertIn("'ritual_gone'", said)
        self.assertIn('ships no ritual of that name', said)

  def test_a_ritual_of_two_parts_seen_from_one(self) -> None:
    """A ritual two parts list is of the first of them its part sees,
    found once and kept."""
    self._shared()
    self.assertEqual(
        Rituals._findPart('ritual_bar', 'QtGraphsWidgets'), 'QtGraphs')
    self.assertEqual(Rituals._findPart('ritual_bar', 'QtCharts'),
                     'QtCharts')
    with mock.patch.object(Rituals, 'getPartOrder') as order:
      self.assertEqual(
          Rituals._findPart('ritual_bar', 'QtGraphsWidgets'), 'QtGraphs')
    order.assert_not_called()

  def test_a_ritual_of_two_parts_neither_installed(self) -> None:
    """Seen from a part that sees neither part installed, it is refused."""
    self._shared()
    with mock.patch.object(Rituals, 'getPartOrder',
                           return_value=('QtDataVis',)):
      with self.assertRaises(LookupError) as caught:
        Rituals._findPart('ritual_bar', 'QtDataVis')
    self.assertIn('none is installed here', str(caught.exception))

  def test_no_ritual_by_its_name_alone(self) -> None:
    """No ritual is run by its name alone, as one two parts list would
    be ambiguous: 'Rituals' has no 'call', and 'callFrom' refuses a part
    that is no 'str'. Seen from no part, a ritual two parts list is
    refused, naming both."""
    self._shared()
    self.assertIs(hasattr(Rituals, 'call'), False)
    with self.assertRaises(TypeException):
      Rituals.callFrom(None, 'ritual_bar')
    with self.assertRaises(LookupError) as caught:
      Rituals._findPart('ritual_bar', None)
    self.assertIn('QtCharts and QtGraphs', str(caught.exception))

  def test_bytes_kept_while_an_object_is_made(self) -> None:
    """While a keeper is set, 'callFrom' puts every bytes or bytearray
    it hands a ritual into it as well, and nothing else; 'keepBytesIn'
    gives back the keeper set before, and refuses what is no list."""
    handed = []
    with mock.patch.object(
        Rituals, '_findPart', lambda name, part: part), \
        mock.patch.object(
            Rituals, '_runIn',
            lambda part, name, args: handed.append(args) or 7):
      kept = []
      self.assertIsNone(Rituals.keepBytesIn(kept))
      try:
        text, letters = b'delta', bytearray(b'abc')
        self.assertEqual(
            Rituals.callFrom('QtCore', 'ritual_x', 3, text, letters, 'q'),
            7)
      finally:
        self.assertIs(Rituals.keepBytesIn(None), kept)
      self.assertEqual(len(kept), 2)
      self.assertIs(kept[0], text)
      self.assertIs(kept[1], letters)
      Rituals.callFrom('QtCore', 'ritual_x', b'later')
      self.assertEqual(len(kept), 2)
    with self.assertRaises(TypeException):
      Rituals.keepBytesIn(('not', 'a', 'list'))

  def test_bytes_kept_for_each_thread(self) -> None:
    """Each thread has a keeper of its own: bytes handed in another
    thread never go into this thread's, a thread finds none set but its
    own, and none is left behind once each is put back."""
    handed = []
    mine, theirs = [], []
    seen = dict()
    inside, goOn = threading.Event(), threading.Event()

    def other() -> None:
      seen['before'] = Rituals.getBytesKeeper()
      self.assertIsNone(Rituals.keepBytesIn(theirs))
      Rituals.callFrom('QtCore', 'ritual_x', b'theirs')
      inside.set()
      goOn.wait(10)
      seen['after'] = Rituals.keepBytesIn(None)

    with mock.patch.object(
        Rituals, '_findPart', lambda name, part: part), \
        mock.patch.object(
            Rituals, '_runIn',
            lambda part, name, args: handed.append(args) or 7):
      self.assertIsNone(Rituals.keepBytesIn(mine))
      thread = threading.Thread(target=other)
      thread.start()
      self.assertTrue(inside.wait(10))
      Rituals.callFrom('QtCore', 'ritual_x', b'mine')
      self.assertIs(Rituals.getBytesKeeper(), mine)
      self.assertIs(Rituals.keepBytesIn(None), mine)
      goOn.set()
      thread.join(10)
    self.assertIsNone(seen['before'])
    self.assertIs(seen['after'], theirs)
    self.assertEqual(mine, [b'mine'])
    self.assertEqual(theirs, [b'theirs'])
    self.assertIsNone(Rituals.getBytesKeeper())
    self.assertEqual(Rituals.__bytes_keepers__, {})

  def test_no_file_runs_a_ritual_by_its_name_alone(self) -> None:
    """No file of the package runs a ritual without its part: each
    names it, as 'Rituals.callFrom('QtCore', ...)', or runs it through
    an object, whose 'Ugly' knows its part."""
    import cutienator
    root = os.path.dirname(cutienator.__file__)
    found = []
    for folder, _, names in os.walk(root):
      for name in names:
        if not name.endswith('.py'):
          continue
        path = os.path.join(folder, name)
        with open(path, encoding='utf-8') as file:
          if 'Rituals.call(' in file.read():
            found.append(os.path.relpath(path, root))
    self.assertEqual(found, [])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  TEXT   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _textual(self) -> Any:
    """Replaces making, reading and dropping a text, and gives the three
    stand-ins: each text made is a number, read back as 'read N'."""
    made = mock.patch.object(
        Rituals, '_makeText', side_effect=lambda text: 1000 + len(text))
    read = mock.patch.object(
        Rituals, '_readText', side_effect=lambda address: 'read %d' % (
            address,))
    drop = mock.patch.object(Rituals, '_dropText')
    stand = (made.start(), read.start(), drop.start())
    self.addCleanup(mock.patch.stopall)
    return stand

  def test_a_ritual_taking_text(self) -> None:
    """Each 'str' where the sigil says text is made a text, passed, and
    dropped after; the other arguments pass as they are."""
    made, read, drop = self._textual()
    ritual = mock.Mock(return_value=7)
    back = Rituals._callWithText(
        ritual, ('int', 'address', 'text', 'int'), (5, 'cute', 9, 'extra'))
    self.assertEqual(back, 7)
    ritual.assert_called_once_with(5, 1004, 9, 'extra')
    drop.assert_called_once_with(1004)
    read.assert_not_called()

  def test_a_ritual_giving_text(self) -> None:
    """A text given back is read as a 'str', and dropped."""
    made, read, drop = self._textual()
    ritual = mock.Mock(return_value=2000)
    back = Rituals._callWithText(ritual, ('text', 'address'), (5,))
    self.assertEqual(back, 'read 2000')
    drop.assert_called_once_with(2000)

  def test_the_texts_made_are_dropped_when_it_raises(self) -> None:
    """When the ritual raises, every text made is dropped all the same."""
    made, read, drop = self._textual()
    ritual = mock.Mock(side_effect=RuntimeError('broke'))
    with self.assertRaises(RuntimeError):
      Rituals._callWithText(ritual, ('nothing', 'text', 'text'), ('a', 'bc'))
    self.assertEqual(drop.call_args_list, [mock.call(1001), mock.call(1002)])

  def test_a_text_must_be_a_str(self) -> None:
    """A text made of what is no 'str' is refused before anything runs."""
    with self.assertRaises(TypeException):
      Rituals._makeText(b'bytes')
    with self.assertRaises(TypeException):
      Rituals._makeText(None)

  def test_none_where_a_ritual_takes_text(self) -> None:
    """None where the sigil says text is made the null text of Qt,
    'QString()', passed, and dropped after, beside a 'str' made a
    text as before."""
    made, read, drop = self._textual()
    null = mock.patch.object(
        Rituals, '_makeNullText', return_value=3000).start()
    ritual = mock.Mock(return_value=True)
    back = Rituals._callWithText(
        ritual, ('bool', 'address', 'text', 'text', 'text'),
        (5, 'app_de', None, ''))
    self.assertIs(back, True)
    ritual.assert_called_once_with(5, 1006, 3000, 1000)
    null.assert_called_once_with()
    self.assertEqual(made.call_args_list, [mock.call('app_de'),
                                           mock.call('')])
    self.assertEqual(drop.call_args_list,
                     [mock.call(1006), mock.call(3000), mock.call(1000)])

  def test_what_is_neither_text_nor_none_is_refused(self) -> None:
    """Something neither a 'str' nor None where the sigil says text is
    refused with TypeException naming both; the ritual does not run, and
    each text made before it is dropped."""
    made, read, drop = self._textual()
    ritual = mock.Mock()
    for wrong in (b'bytes', 5, ['a']):
      with self.subTest(wrong=wrong):
        drop.reset_mock()
        with self.assertRaises(TypeException) as caught:
          Rituals._callWithText(
              ritual, ('nothing', 'text', 'text'), ('cute', wrong))
        said = str(caught.exception)
        self.assertIn("'str'", said)
        self.assertIn("'NoneType'", said)
        drop.assert_called_once_with(1004)
    ritual.assert_not_called()

  def test_the_null_text_of_qt(self) -> None:
    """The null text is made by the ritual making a QString, handed no
    letters, as Qt's 'QString(nullptr, 0)' makes 'QString()'."""
    opened = mock.Mock()
    make = getattr(opened, Rituals.__text_make_ritual__)
    make.return_value = 4000
    with mock.patch.object(Rituals, 'getOpened', return_value=opened) as \
        getting:
      self.assertEqual(Rituals._makeNullText(), 4000)
    getting.assert_called_once_with('QtCore')
    make.assert_called_once_with(None, 0)

  def test_text_given_or_held_is_never_none(self) -> None:
    """What a Python function called by Qt gives back for text, and text
    held for Qt to change, is a 'str': None is refused there, as Qt's
    function wants a text of its own."""
    for making in (Rituals.giveText, Rituals.holdText):
      with self.subTest(making=making.__name__):
        with self.assertRaises(TypeException):
          making(None)

  def test_the_texts_a_program_was_started_with(self) -> None:
    """The texts are kept as Qt takes them, a count and a list ending in
    nothing, and the two addresses given; what is no list of 'str' is
    refused."""
    count, texts = Rituals.keepStartTexts(['cutie', 'rätsel'])
    self.assertEqual(ctypes.c_int.from_address(count).value, 2)
    listed = (ctypes.c_char_p * 3).from_address(texts)
    self.assertEqual(
        [*listed], ['cutie'.encode(), 'rätsel'.encode(), None])
    self.assertEqual(len(Rituals.__start_texts__), 1)
    self.assertEqual(len(Rituals.keepStartTexts(('a',))), 2)
    with self.assertRaises(TypeException):
      Rituals.keepStartTexts('cutie')
    with self.assertRaises(TypeException):
      Rituals.keepStartTexts(['cutie', 3])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PYTHON CALLED BY QT  # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_python_function_c_can_call(self) -> None:
    """A Python function made into one of C takes the object, what the
    sigil says, and where to say it handled the call."""
    self._ritual('QtCore', 'q_app', {name: ['nothing'] for name in _LOOP})
    call = Rituals.createCall(
        'int', ('int', 'double'), lambda this, x, y, handled: x + int(y))
    self.assertIsInstance(call, ctypes._CFuncPtr)
    self.assertEqual(call(None, 40, 2.0, None), 42)

  def test_a_python_function_of_text_or_unknown_words(self) -> None:
    """Text, and words that are none of a sigil's, are refused."""
    self._ritual('QtCore', 'q_app', {name: ['nothing'] for name in _LOOP})
    for gives, takes in (('text', ()), ('int', ('text',)),
                         ('pointer', ()), ('int', ('vector',))):
      with self.subTest(gives=gives, takes=takes):
        with self.assertRaises(ValueError):
          Rituals.createCall(gives, takes, print)

  def test_a_python_function_needs_the_rituals_of_the_loop(self) -> None:
    """Without each ritual that stops Qt's loop, a Python function cannot
    be handed to Qt: the one missing is named."""
    for missing in _LOOP:
      with self.subTest(missing=missing):
        Rituals.__ritual_sigils__ = None
        Rituals.__ritual_parts__ = None
        self._ritual('QtCore', 'q_other', {
            name: ['nothing'] for name in (*_LOOP, 'ritual_other')
            if name != missing})
        with self.assertRaises(LookupError) as caught:
          Rituals.createCall('int', (), print)
        self.assertIn("'%s'" % missing, str(caught.exception))

  def _qtOfLoops(self, raised: Optional[int], loops: int = 0) -> Any:
    """A target file of QtCore that gives an address for an exception kept,
    and how many loops run in this thread, that of the application."""
    opened, here = mock.Mock(), threading.get_ident()
    opened.ritual_cute_raise_kept.return_value = raised
    opened.ritual_cute_raise_elsewhere.return_value = raised
    opened.ritual_cute_application_thread.return_value = here
    opened.ritual_cute_loops_here.side_effect = lambda: (
        loops if threading.get_ident() == here else -1)
    opened.ritual_cute_thread_number.side_effect = threading.get_ident
    opened.ritual_cute_thread_here.side_effect = threading.get_ident
    opened.ritual_cute_thread_is_pooled.return_value = False
    opened.ritual_cute_thread_is_made.return_value = True
    return opened

  @staticmethod
  def _elsewhere(*exceptions: BaseException) -> None:
    """Keeps some in a thread that is over a moment later."""

    def keeps() -> None:
      """Runs there."""
      for exception in exceptions:
        Rituals.keepException(exception)

    thread = threading.Thread(target=keeps)
    thread.start()
    thread.join(10)

  def test_an_exception_raised_while_qt_called_python(self) -> None:
    """The first exception is kept and Qt's loops are told of it; a later
    one is not kept; raising it gives it back once, and tells them that it
    goes on in their own thread."""
    opened = self._qtOfLoops(5678)
    first, later = ValueError('first'), ValueError('later')
    with mock.patch.object(Rituals, 'getOpened', return_value=opened):
      self.assertIs(Rituals.hasKeptException(), False)
      Rituals.keepException(first)
      Rituals.keepException(later)
      opened.ritual_cute_raise_kept.assert_called_once_with()
      opened.ritual_cute_raise_goes.assert_not_called()
      self.assertIs(Rituals.hasKeptException(), True)
      with self.assertRaises(ValueError) as caught:
        Rituals._raiseKept()
      self.assertIs(caught.exception, first)
      opened.ritual_cute_raise_goes.assert_called_once_with(5678, True)
      self.assertIs(Rituals.hasKeptException(), False)
      Rituals._raiseKept()
      opened.ritual_cute_raise_goes.assert_called_once_with(5678, True)

  def test_an_exception_raised_in_another_thread_of_qt(self) -> None:
    """The thread of the application raises it, and no other, where no loop
    of its own runs; the loops of the thread it came from are told that it is
    not theirs any more: they end. No function is passed over for it. Of two
    that thread raised it is the first."""
    opened = self._qtOfLoops(5678)
    with mock.patch.object(Rituals, 'getOpened', return_value=opened):
      self._elsewhere(KeyError('in a worker'), KeyError('one more'))
      self.assertIs(Rituals.hasKeptException(), False)
      thread = threading.Thread(target=Rituals._raiseKept)
      thread.start()
      thread.join(10)
      opened.ritual_cute_raise_goes.assert_not_called()
      with self.assertRaises(KeyError) as caught:
        Rituals._raiseKept()
      self.assertEqual(caught.exception.args, ('in a worker',))
      Rituals._raiseKept()
    opened.ritual_cute_raise_goes.assert_called_once_with(5678, False)

  def test_an_exception_the_loop_hears_of(self) -> None:
    """Where a loop runs in that thread, a call of it that comes back raises
    nothing: the loop hears of it, and it is kept there from then on."""
    opened = self._qtOfLoops(5678, 1)
    with mock.patch.object(Rituals, 'getOpened', return_value=opened):
      self._elsewhere(KeyError('in a worker'))
      Rituals._raiseKept()
      key, = opened.ritual_cute_raise_elsewhere.call_args[0]
      RaisedElsewhere._hear(key)
      opened.ritual_cute_raise_goes.assert_called_once_with(5678, False)
      self.assertIs(Rituals.hasKeptException(), True)
      opened.ritual_cute_raise_kept.assert_called_once_with()
      with self.assertRaises(KeyError):
        Rituals._raiseKept()
      RaisedElsewhere._hear(key)
      self.assertIs(Rituals.hasKeptException(), False)

  def test_an_exception_heard_of_behind_another(self) -> None:
    """The loop hears of it while one of its own is on its way: that one goes
    first, and the next call that comes back raises it."""
    opened = self._qtOfLoops(5678, 1)
    with mock.patch.object(Rituals, 'getOpened', return_value=opened):
      self._elsewhere(KeyError('in a worker'))
      Rituals.keepException(ValueError('here'))
      RaisedElsewhere._hear(
          *opened.ritual_cute_raise_elsewhere.call_args[0])
      for kind in (ValueError, KeyError):
        with self.assertRaises(kind):
          Rituals._raiseKept()
      Rituals._raiseKept()

  def test_an_exception_raised_before_the_loops_are_told(self) -> None:
    """Another thread raises it while the one it came from is still telling
    Qt of it: nothing is left behind for the next one."""
    opened, main = self._qtOfLoops(None), []

    def raisedMeanwhile(_: int) -> int:
      """The thread of the application takes it."""
      main.append(RaisedElsewhere.take(None))
      return 5678

    opened.ritual_cute_raise_elsewhere.side_effect = raisedMeanwhile
    problem = ValueError('mine')
    with mock.patch.object(Rituals, 'getOpened', return_value=opened):
      self._elsewhere(problem)
    self.assertEqual(main, [problem])
    opened.ritual_cute_raise_goes.assert_called_once_with(5678, False)
    self.assertIs(Rituals.hasKeptException(), False)
    self.assertFalse(RaisedElsewhere.__on_their_way__)

  def test_an_exception_with_no_loop_running(self) -> None:
    """With no loop of Qt running, as when Python itself called into
    Qt, the exception is kept and there is nothing to tell."""
    opened = self._qtOfLoops(None)
    with mock.patch.object(Rituals, 'getOpened', return_value=opened):
      Rituals.keepException(ValueError('alone'))
      with self.assertRaises(ValueError):
        Rituals._raiseKept()
    opened.ritual_cute_raise_goes.assert_not_called()

  def test_two_threads_raising_at_once(self) -> None:
    """Each of two threads of Qt's own raises one: both are kept, the call
    that comes back raises the first, and the next one the second."""
    opened = self._qtOfLoops(5678)
    with mock.patch.object(Rituals, 'getOpened', return_value=opened):
      first, second = ValueError('first'), ValueError('second')
      both = threading.Barrier(2)

      def keeps(problem: ValueError) -> None:
        """Runs in either, and stays until both have kept theirs."""
        if problem is second:
          both.wait(10)
        Rituals.keepException(problem)
        if problem is first:
          both.wait(10)
        both.wait(10)

      threads = [threading.Thread(target=keeps, args=(problem,))
                 for problem in (first, second)]
      for thread in threads:
        thread.start()
      for thread in threads:
        thread.join(10)
      self.assertEqual(len(RaisedElsewhere.__on_their_way__), 2)
      for problem in (first, second):
        with self.assertRaises(ValueError) as caught:
          Rituals._raiseKept()
        self.assertIs(caught.exception, problem)
      Rituals._raiseKept()

  def test_what_a_python_function_gave(self) -> None:
    """What a function called by Qt gave is kept until the next one
    called in the same thread gives something: what one gives in another
    thread meanwhile keeps it, as C++ may not have copied it yet."""
    given, later = object(), object()
    Rituals.keepGiven(given)
    here = threading.get_ident()
    self.assertIs(Rituals.__kept_given__[here], given)
    elsewhere = object()
    thread = threading.Thread(target=Rituals.keepGiven, args=(elsewhere,))
    thread.start()
    thread.join(10)
    self.assertIs(Rituals.__kept_given__[here], given)
    self.assertIs(Rituals.__kept_given__[thread.ident], elsewhere)
    Rituals.keepGiven(later)
    self.assertIs(Rituals.__kept_given__[here], later)

  def test_what_an_ended_thread_gave_is_let_go_of(self) -> None:
    """What a thread Python started gave is let go of once that thread
    has ended, at the next value a thread gives that holds none yet, or
    that a thread of the same number gives after it ended. What a thread
    still running gave stays. A value let go of whose finalizer has a
    Python function give a value again, as a delete ritual may have Qt
    call one, does not stop the thread."""

    class Given:
      """A value given back, which says when Python lets go of it."""

    mine, first, second = Given(), Given(), Given()
    gone = []

    def letGo() -> None:
      """Says it, and gives a value again, in the thread letting go."""
      gone.append('first')
      Rituals.keepGiven(object())

    weakref.finalize(first, letGo)
    Rituals.keepGiven(mine)
    here = threading.get_ident()
    self.assertIs(
        Rituals.__given_threads__[here], threading.current_thread())
    thread = threading.Thread(target=Rituals.keepGiven, args=(first,))
    thread.start()
    thread.join(10)
    self.assertIs(Rituals.__kept_given__[thread.ident], first)
    del first
    self.assertEqual(gone, [])
    later = threading.Thread(target=Rituals.keepGiven, args=(second,))
    later.start()
    later.join(10)
    self.assertIs(later.is_alive(), False)
    self.assertEqual(gone, ['first'])
    self.assertIs(Rituals.__kept_given__[later.ident], second)
    self.assertIs(Rituals.__kept_given__[here], mine)

  def test_a_thread_of_a_number_still_kept(self) -> None:
    """A thread Python started is noted, and what it gave let go of once
    it has ended, also where a thread Python did not start had its number
    before and what that one gave is still kept under it."""

    class Given:
      """A value given back, which says when Python lets go of it."""

    given = Given()
    gone = []
    noted = []
    weakref.finalize(given, gone.append, 'given')

    def function() -> None:
      """Gives a value where an earlier one of the number is kept."""
      here = threading.get_ident()
      Rituals.__kept_given__[here] = object()
      Rituals.keepGiven(given)
      noted.append(Rituals.__given_threads__.get(here, None))

    thread = threading.Thread(target=function)
    thread.start()
    thread.join(10)
    self.assertEqual(noted, [thread])
    del given
    self.assertEqual(gone, [])
    Rituals.keepGiven(object())
    self.assertEqual(gone, ['given'])
    self.assertNotIn(thread.ident, Rituals.__given_threads__)
    self.assertNotIn(thread.ident, Rituals.__kept_given__)

  def test_no_value_is_let_go_of_while_another_thread_waits(self) -> None:
    """A finalizer may wait for another thread that gives a value: no
    value is let go of while 'keepGiven' keeps other threads out, neither
    the one whose place is taken, nor that of an ended thread, nor one
    the ended thread itself holds."""

    class Given:
      """A value given back, which says when Python lets go of it."""

    waited = []

    def waitFor(name: str) -> None:
      """Waits for another thread to give a value, and says whether that
      thread came through."""
      other = threading.Thread(target=Rituals.keepGiven, args=(object(),))
      other.start()
      other.join(2)
      waited.append((name, other.is_alive()))

    replaced, ended, held = Given(), Given(), Given()
    weakref.finalize(replaced, waitFor, 'replaced')
    weakref.finalize(ended, waitFor, 'ended')
    weakref.finalize(held, waitFor, 'held')
    thread = threading.Thread(target=Rituals.keepGiven, args=(ended,))
    thread.held = held
    thread.start()
    thread.join(10)
    del thread, ended, held
    self.assertEqual(waited, [])
    Rituals.keepGiven(replaced)
    self.assertEqual(
        sorted(waited), [('ended', False), ('held', False)])
    del replaced
    Rituals.keepGiven(object())
    self.assertEqual(waited[2:], [('replaced', False)])

  def test_an_ended_thread_of_the_same_number_is_let_go_of_unlocked(
      self) -> None:
    """Where an ended thread had the number of the thread giving a
    value, and holds a value whose finalizer waits for another thread
    that gives one, it is let go of while 'keepGiven' keeps no thread
    out, also where letting go of the value before has a function give
    one in this thread, so that 'keepGiven' goes round once more (the
    ledger's P26)."""

    class Given:
      """A value given back, which says when Python lets go of it."""

    waited = []

    def waitFor(name: str) -> None:
      """Waits for another thread to give a value, and says whether that
      thread came through."""
      other = threading.Thread(target=Rituals.keepGiven, args=(object(),))
      other.start()
      other.join(2)
      waited.append((name, other.is_alive()))

    ident = threading.get_ident()
    ended = threading.Thread(target=lambda: None)
    ended.start()
    ended.join(10)
    held, before, between = Given(), Given(), Given()
    weakref.finalize(held, waitFor, 'held')
    weakref.finalize(before, Rituals.keepGiven, between)
    ended.held = held
    Rituals.keepGiven(before)
    with Rituals.__given_lock__:
      Rituals.__given_threads__[ident] = ended
    del ended, held, before, between
    given = Given()
    Rituals.keepGiven(given)
    self.assertEqual(waited, [('held', False)])
    self.assertIs(Rituals.__kept_given__[ident], given)

  def test_a_value_given_as_an_ended_thread_is_let_go_of(self) -> None:
    """Where an ended thread had the number of the thread giving a
    value, and holds a value whose finalizer has a function give one in
    this thread, the value just given is the one that stays kept: the
    ended thread is let go of before 'keepGiven' looks whether its
    value stayed, not as it returns (the ledger's P26)."""

    class Given:
      """A value given back, which says when Python lets go of it."""

    ident = threading.get_ident()
    ended = threading.Thread(target=lambda: None)
    ended.start()
    ended.join(10)
    held, other = Given(), Given()
    weakref.finalize(held, Rituals.keepGiven, other)
    ended.held = held
    Rituals.keepGiven(object())
    with Rituals.__given_lock__:
      Rituals.__given_threads__[ident] = ended
    del ended, held, other
    given = Given()
    Rituals.keepGiven(given)
    self.assertIs(Rituals.__kept_given__[ident], given)

  def test_a_value_given_while_another_is_let_go_of(self) -> None:
    """Where letting go of the value before has a Python function give
    one in the same thread, as a delete ritual may have Qt call one, the
    value just given is the one that stays kept."""

    class Given:
      """A value given back, which says when Python lets go of it."""

    before, given, between = Given(), Given(), Given()
    gone = []
    weakref.finalize(before, Rituals.keepGiven, between)
    weakref.finalize(between, gone.append, 'between')
    Rituals.keepGiven(before)
    del before, between
    Rituals.keepGiven(given)
    self.assertIs(
        Rituals.__kept_given__[threading.get_ident()], given)
    self.assertEqual(gone, ['between'])

  def test_a_thread_python_did_not_start_is_not_noted(self) -> None:
    """Of a thread Python did not start, Python cannot tell when it ends:
    what it gave is never let go of for that, even where Python made an
    object for the thread there, as 'threading.current_thread' does."""
    idents = []

    def function() -> None:
      threading.current_thread()
      idents.append(threading.get_ident())
      Rituals.keepGiven(object())

    self._runOnForeignThread(function)
    self.assertNotIn(idents[0], Rituals.__given_threads__)
    self.assertIn(idents[0], Rituals.__kept_given__)

  @staticmethod
  def _runOnForeignThread(function: Any) -> None:
    """Runs a Python function on a thread Python did not start, as one of
    Qt's own, through a function of C 'ctypes' builds around it, and
    waits for the thread to end."""
    if sys.platform == 'win32':
      kernel32 = ctypes.WinDLL('kernel32')
      shape = ctypes.WINFUNCTYPE(ctypes.c_ulong, ctypes.c_void_p)
      start = shape(lambda arg: function() or 0)
      kernel32.CreateThread.restype = ctypes.c_void_p
      kernel32.CreateThread.argtypes = (
          ctypes.c_void_p, ctypes.c_size_t, shape, ctypes.c_void_p,
          ctypes.c_ulong, ctypes.c_void_p)
      handle = kernel32.CreateThread(None, 0, start, None, 0, None)
      if not handle:
        raise OSError('CreateThread made no thread')
      kernel32.WaitForSingleObject.argtypes = (
          ctypes.c_void_p, ctypes.c_ulong)
      kernel32.WaitForSingleObject(handle, 0xFFFFFFFF)
      kernel32.CloseHandle.argtypes = (ctypes.c_void_p,)
      kernel32.CloseHandle(handle)
      return
    libc = ctypes.CDLL(None)
    shape = ctypes.CFUNCTYPE(ctypes.c_void_p, ctypes.c_void_p)
    start = shape(lambda arg: function())
    thread = ctypes.c_void_p()
    libc.pthread_create.argtypes = (
        ctypes.POINTER(ctypes.c_void_p), ctypes.c_void_p, shape,
        ctypes.c_void_p)
    libc.pthread_create.restype = ctypes.c_int
    if libc.pthread_create(ctypes.byref(thread), None, start, None):
      raise OSError('pthread_create made no thread')
    libc.pthread_join.argtypes = (ctypes.c_void_p, ctypes.c_void_p)
    libc.pthread_join(thread, None)

  def test_what_a_python_function_gave_on_a_thread_of_qt(self) -> None:
    """On a thread Python did not start, as one of Qt's own, what a
    function called by C gave stays kept after the function returned to
    C, where C++ copies it, and after the thread ended. A
    'threading.local' would not do: Python lets go of what one holds
    for such a thread as each call from C returns, before C++ copied
    it."""

    class Given:
      """A value given back, which says when Python lets go of it."""

    events = []
    idents = []

    def function() -> None:
      given = Given()
      weakref.finalize(given, events.append, 'let go')
      idents.append(threading.get_ident())
      Rituals.keepGiven(given)
      events.append('returns to C')

    self._runOnForeignThread(function)
    self.assertEqual(events, ['returns to C'])
    self.assertNotEqual(idents, [threading.get_ident()])
    self.assertIsInstance(Rituals.__kept_given__[idents[0]], Given)

  def test_text_handed_to_and_from_python(self) -> None:
    """'takeText' and 'giveText' read and make a text of Qt."""
    with mock.patch.object(Rituals, '_readText', return_value='cute'), \
        mock.patch.object(Rituals, '_makeText', return_value=7) as make:
      self.assertEqual(Rituals.takeText(9), 'cute')
      self.assertEqual(Rituals.giveText('cute'), 7)
    make.assert_called_once_with('cute')

  def test_text_written_into_a_text_of_qt(self) -> None:
    """'writeText' writes a 'str' into a text of Qt by the ritual of
    'QString::assign', and refuses what is no 'str' before anything
    runs."""
    with mock.patch.object(Rituals, 'callFrom') as calling:
      Rituals.writeText(9, 'cute')
      calling.assert_called_once_with(
          'QtCore', Rituals.__text_assign_ritual__, 9, 'cute')
      for wrong in (b'cute', 5, None):
        with self.subTest(wrong=wrong):
          with self.assertRaises(TypeException):
            Rituals.writeText(9, wrong)
      self.assertEqual(calling.call_count, 1)

  def test_text_held_for_a_call(self) -> None:
    """'holdText' makes a text of Qt; 'releaseText' reads it as Qt left
    it and removes it, also when reading raises."""
    with mock.patch.object(Rituals, '_makeText', return_value=7) as make:
      self.assertEqual(Rituals.holdText('cute'), 7)
    make.assert_called_once_with('cute')
    with mock.patch.object(Rituals, '_readText', return_value='left'), \
        mock.patch.object(Rituals, '_dropText') as drop:
      self.assertEqual(Rituals.releaseText(7), 'left')
    drop.assert_called_once_with(7)
    with mock.patch.object(Rituals, '_readText',
                           side_effect=RuntimeError('read')), \
        mock.patch.object(Rituals, '_dropText') as drop:
      with self.assertRaises(RuntimeError):
        Rituals.releaseText(8)
    drop.assert_called_once_with(8)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SUMMONING  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_summon_of_a_part(self) -> None:
    """A part's build is told its ritual files, its target file, its
    files of Qt, what static libraries need, the libraries outside Qt
    and the parts it looks in."""
    self._ordered()
    with mock.patch.object(Linux, 'readOutsideLibraries',
                           return_value=('/l/libzstd.so.1',)):
      build = Rituals.createPartSummon('QtAlpha')
      outside = Rituals.getPartOutsideLibraries('QtAlpha')
    self.assertEqual(build.getRitualFiles(),
                     Rituals.getPartCompiledFiles('QtAlpha'))
    self.assertEqual(build.getTargetFile(), Rituals.getTargetFile('QtAlpha'))
    self.assertEqual(build.getQtSharedObjects(),
                     Rituals.getPartSharedObjects('QtAlpha'))
    self.assertEqual(build.getStaticDependencies(),
                     Rituals.getPartStaticDependencies('QtAlpha'))
    self.assertEqual(build.getOutsideLibraries(), outside)
    self.assertEqual(outside, ('/l/libzstd.so.1',))
    self.assertEqual(build.getComponents(),
                     Rituals.getPartComponents('QtAlpha'))

  def test_summoning_one_part(self) -> None:
    """A part built gives its target file; one its build refuses raises,
    naming the part."""
    build = mock.Mock()
    build.run.return_value = '/x/libcutienator_QtCute.so'
    with mock.patch.object(Rituals, 'createPartSummon', return_value=build):
      self.assertEqual(Rituals._summonPart('QtCute'),
                       '/x/libcutienator_QtCute.so')
      build.run.side_effect = RuntimeError('refused')
      with self.assertRaises(RuntimeError) as caught:
        Rituals._summonPart('QtCute')
    self.assertIn('The target file of QtCute was not built. refused',
                  str(caught.exception))

  def test_summoning_every_part(self) -> None:
    """Every built part is summoned; a part that cannot be built gets its
    placeholder, saying why, and nothing is raised; the target files
    built are given."""
    for part in ('QtGood', 'QtBroken', 'QtLacking'):
      self._ritual(part, 'q_a', {})
      self._qt(part)
    good = Rituals.getTargetFile('QtGood')

    def summonPart(part: str) -> str:
      if part == 'QtBroken':
        raise RuntimeError('The target file of QtBroken was not built.')
      if part == 'QtLacking':
        raise OSError('no libQt6Lacking.so.6')
      return good

    with mock.patch.object(Rituals, '_summonPart', side_effect=summonPart):
      self.assertEqual(Rituals.summon(), (good,))
    for part, said in (
        ('QtBroken', 'The target file of QtBroken was not built.'),
        ('QtLacking', 'OSError: no libQt6Lacking.so.6')):
      with self.subTest(part=part):
        self.assertEqual(Summon.readNotBuilt(Summon.getLeftOutFileOf(
            Rituals.getTargetFile(part))), said)

  def test_summoning_where_an_old_target_file_stays(self) -> None:
    """When the old target file of a part that failed cannot be removed,
    as one open in another program on Windows, 'summon' raises the
    OSError, as it says."""
    self._ritual('QtBroken', 'q_a', {})
    self._qt('QtBroken')
    with mock.patch.object(Rituals, '_summonPart',
                           side_effect=RuntimeError('not built')), \
        mock.patch.object(Summon, 'writeNotBuilt',
                          side_effect=PermissionError('in use')):
      with self.assertRaises(OSError) as caught:
        Rituals.summon()
    self.assertIn('in use', str(caught.exception))

  def test_summoning_with_one_job(self) -> None:
    """A machine not saying how many processors it has summons one part
    at a time."""
    self._ritual('QtGood', 'q_a', {})
    self._qt('QtGood')
    with mock.patch.object(os, 'cpu_count', return_value=None), \
        mock.patch.object(Rituals, '_summonPart', return_value='/t.so'):
      self.assertEqual(Rituals.summon(), ('/t.so',))

  def test_summoning_nothing(self) -> None:
    """With no ritual file of a part Qt has, there is nothing to summon."""
    self._ritual('QtFar', 'q_a', {})
    with self.assertRaises(FileNotFoundError) as caught:
      Rituals.summon()
    self.assertIn(self.rituals, str(caught.exception))

  def test_summoning_after_a_ritual_ran(self) -> None:
    """Once a target file is open, nothing is summoned in this Python."""
    Rituals.__opened_targets__['QtCore'] = object()
    with self.assertRaises(RuntimeError) as caught:
      Rituals.summon()
    self.assertIn('already open', str(caught.exception))
