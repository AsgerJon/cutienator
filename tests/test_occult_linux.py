"""
TestOccultLinux tests 'Linux', which says how ritual files are compiled
and opened on Linux.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import io
import os
import struct
import tempfile
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.work_test import BaseTest

from cutienator.occult import Linux, System

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional, Sequence


class TestOccultLinux(BaseTest):
  """
  Tests what 'Linux' answers: the names of Qt's files, what 'clang++'
  and the linker are told, how Qt is opened and where a usual install
  of Qt is found.

  What to know before adding a test
  ---------------------------------

  - What 'Linux' answers is text, the same on every system, so these
    tests run anywhere.
  - Opening a file with 'ctypes' and reading '/proc/self/maps' touch the
    machine. A test of either replaces 'ctypes.CDLL', and the file read,
    for its own length, so it sees what would be opened and read.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _maps(*lines: str) -> Any:
    """A stand-in for 'open' that gives the lines as '/proc/self/maps'."""
    realOpen = open

    def fakeOpen(path: str, *args: Any, **kwargs: Any) -> Any:
      if path == '/proc/self/maps':
        return io.StringIO(''.join('%s\n' % line for line in lines))
      return realOpen(path, *args, **kwargs)

    return fakeOpen

  @staticmethod
  def _writeElf(
      path: str,
      needed: Sequence[str],
      ownName: Optional[str] = None,
      wide: bool = True,
      order: str = '<',
      **kwargs: Any,
  ) -> None:
    """
    Writes a shared object of ELF as small as 'readDynamicNames' reads:
    the header, a segment loaded at 0x1000 holding the whole file, the
    dynamic segment, the table of names and the dynamic section, naming
    'needed' and 'ownName'. 'wide' gives 64 bits, else 32; 'order' is
    the byte order. Keywords leave out a piece, each 'False': 'load'
    the loaded segment, the table then given by its place in the file;
    'dynamic' the dynamic segment; 'table' the entry giving the table;
    'end' the entry ending the section.
    """
    header = order + ('HHIQQQIHHHHHH' if wide else 'HHIIIIIHHHHHH')
    segment = order + ('IIQQQQQQ' if wide else 'IIIIIIII')
    entry = order + ('qQ' if wide else 'iI')
    names = [*needed, *([] if ownName is None else [ownName])]
    table, indexes = b'\0', []
    for name in names:
      indexes.append(len(table))
      table += name.encode() + b'\0'
    load = kwargs.get('load', True)
    dynamic = kwargs.get('dynamic', True)
    count = int(load) + int(dynamic)
    first = 16 + struct.calcsize(header)
    tableAt = first + count * struct.calcsize(segment)
    base = 0x1000 if load else 0
    entries = [(1, index) for index in indexes[:len(needed)]]
    if ownName is not None:
      entries.append((14, indexes[-1]))
    if kwargs.get('table', True):
      entries.append((5, base + tableAt))
    if kwargs.get('end', True):
      entries.append((0, 0))
    body = b''.join(struct.pack(entry, *pair) for pair in entries)
    dynamicAt = tableAt + len(table)
    total = dynamicAt + len(body)

    def pack(kind: int, offset: int, address: int, size: int) -> bytes:
      if wide:
        return struct.pack(segment, kind, 4, offset, address, address,
                           size, size, 0x1000)
      return struct.pack(segment, kind, offset, address, address, size,
                         size, 4, 0x1000)

    segments = b''
    if load:
      segments += pack(1, 0, base, total)
    if dynamic:
      segments += pack(2, dynamicAt, base + dynamicAt, len(body))
    ident = b'\x7fELF' + bytes((2 if wide else 1,
                                 1 if order == '<' else 2, 1)) + bytes(9)
    head = struct.pack(header, 3, 62, 1, 0, 16 + struct.calcsize(header),
                       0, 0, first, struct.calcsize(segment), count, 0, 0,
                       0)
    with open(path, 'wb') as file:
      file.write(ident + head + segments + table + body)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMES AND FLAGS  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_it_answers_for_linux(self) -> None:
    """'Linux' is a 'System' for the platform 'linux'."""
    self.assertIsInstance(Linux(), System)
    self.assertEqual(Linux.__platform_name__, 'linux')

  def test_the_names_of_qt_files(self) -> None:
    """The shared object, static library and '.prl' file of a part."""
    linux = Linux()
    for part, shared, static, prl in (
        ('QtCore', 'libQt6Core.so.6', 'libQt6Core.a', 'libQt6Core.prl'),
        ('Qt3DCore', 'libQt63DCore.so.6', 'libQt63DCore.a',
         'libQt63DCore.prl'),
        ('QtWebEngineCore', 'libQt6WebEngineCore.so.6',
         'libQt6WebEngineCore.a', 'libQt6WebEngineCore.prl'),
    ):
      with self.subTest(part=part):
        self.assertEqual(linux.getQtFileName(part), shared)
        self.assertEqual(linux.getQtStaticFileName(part), static)
        self.assertEqual(linux.getQtPrlFileName(part), prl)

  def test_compiler_flags(self) -> None:
    """'clang++' makes code for a shared object, its names hidden."""
    self.assertEqual(Linux().getCompilerFlags('/qt/lib'), (
        '-fPIC', '-fvisibility=hidden', '-fvisibility-inlines-hidden'))

  def test_no_objective_c(self) -> None:
    """Objective-C++ is not built on Linux."""
    self.assertIs(Linux().buildsObjectiveC(), False)

  def test_opening_mode(self) -> None:
    """The built file of a part that has QtCharts, QtGraphs or
    QtDataVisualization among its Qt shared objects is opened so that it
    looks a name up in what it names as needed first; every other built
    file in the usual mode of 'ctypes'."""
    names = {
      '/qt/libQt6Core.so.6': ((), 'libQt6Core.so.6'),
      '/qt/libQt6Gui.so.6': (('libQt6Core.so.6',), 'libQt6Gui.so.6'),
      '/qt/libQt6Graphs.so.6': (('libQt6Gui.so.6',), 'libQt6Graphs.so.6'),
      '/qt/libQt6Charts.so.6': (('libQt6Gui.so.6',), 'libQt6Charts.so.6'),
      '/qt/libQt6DataVisualization.so.6': (
        ('libQt6Gui.so.6',), 'libQt6DataVisualization.so.6'),
      '/qt/libQt6GraphsWidgets.so.6': (
        ('libQt6Graphs.so.6',), 'libQt6GraphsWidgets.so.6'),
    }
    reading = mock.patch.object(
        Linux, 'readDynamicNames', side_effect=lambda path: names[path])
    deep = mock.patch.object(os, 'RTLD_DEEPBIND', 8, create=True)
    core, gui = '/qt/libQt6Core.so.6', '/qt/libQt6Gui.so.6'
    with reading, deep:
      linux = Linux()
      self.assertEqual(linux.getOpeningMode(), ctypes.DEFAULT_MODE)
      self.assertEqual(
          linux.getOpeningMode(core, gui), ctypes.DEFAULT_MODE)
      for sharing in ('/qt/libQt6Graphs.so.6', '/qt/libQt6Charts.so.6',
                      '/qt/libQt6DataVisualization.so.6',
                      '/qt/libQt6GraphsWidgets.so.6'):
        with self.subTest(sharing=sharing):
          self.assertEqual(linux.getOpeningMode(core, gui, sharing), 8)
      #  A static library is passed by, and names nothing.
      self.assertEqual(
          linux.getOpeningMode(core, '/qt/libQt6AxServer.a'),
          ctypes.DEFAULT_MODE)

  def test_opening_mode_without_deep_binding(self) -> None:
    """A Python that has no 'os.RTLD_DEEPBIND' opens every built file
    in the usual mode."""
    reading = mock.patch.object(
        Linux, 'readDynamicNames',
        return_value=((), 'libQt6Graphs.so.6'))
    held = getattr(os, 'RTLD_DEEPBIND', None)
    if held is not None:
      del os.RTLD_DEEPBIND
    try:
      with reading:
        self.assertEqual(
            Linux().getOpeningMode('/qt/libQt6Graphs.so.6'),
            ctypes.DEFAULT_MODE)
    finally:
      if held is not None:
        os.RTLD_DEEPBIND = held

  def test_a_file_that_is_no_shared_object_shares_no_names(self) -> None:
    """A file that cannot be read as a shared object shares none."""
    for refusal in (OSError('gone'), ValueError('no ELF file')):
      with mock.patch.object(
          Linux, 'readDynamicNames', side_effect=refusal):
        self.assertIs(Linux()._sharesNames('/qt/libQt6Graphs.so.6'), False)

  def test_linker_flags(self) -> None:
    """The linker refuses a name nothing offers, finds Qt where it is,
    offers only the rituals, and joins only what is used."""
    flags = Linux().getLinkerFlags('/qt/lib')
    self.assertEqual(flags[0], '-Wl,--no-undefined')
    self.assertEqual(flags[1], '-Wl,-rpath,/qt/lib')
    self.assertTrue(flags[2].startswith('-Wl,--version-script='))
    self.assertEqual(flags[3], '-Wl,--as-needed')
    self.assertEqual(len(flags), 4)
    offers = flags[2][len('-Wl,--version-script='):]
    self.assertEqual(os.path.basename(offers), 'linux_offers.map')
    self.assertTrue(os.path.isfile(offers))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPENING  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_name_sharing_shared_object_is_opened_to_itself(self) -> None:
    """The Qt shared object of QtGraphs, and one that names it as
    needed, is opened with its own names first as well; QtCore is opened
    as it always was."""
    names = {
      '/qt/libQt6Core.so.6': ((), 'libQt6Core.so.6'),
      '/qt/libQt6Graphs.so.6': (
        ('libQt6Core.so.6',), 'libQt6Graphs.so.6'),
      '/qt/libQt6GraphsWidgets.so.6': (
        ('libQt6Graphs.so.6',), 'libQt6GraphsWidgets.so.6'),
    }
    reading = mock.patch.object(
        Linux, 'readDynamicNames', side_effect=lambda path: names[path])
    deep = mock.patch.object(os, 'RTLD_DEEPBIND', 8, create=True)
    with reading, deep, mock.patch.object(ctypes, 'CDLL') as opened:
      Linux().prepareOpening(*names)
    self.assertEqual(opened.call_args_list, [
        mock.call('/qt/libQt6Core.so.6', mode=ctypes.RTLD_GLOBAL),
        mock.call('/qt/libQt6Graphs.so.6', mode=ctypes.RTLD_GLOBAL | 8),
        mock.call(
            '/qt/libQt6GraphsWidgets.so.6', mode=ctypes.RTLD_GLOBAL | 8),
    ])

  def test_shared_objects_are_opened_for_all(self) -> None:
    """Each shared object is opened with its names for every file after
    it; a static library is passed by, as it has nothing to open."""
    with mock.patch.object(ctypes, 'CDLL') as opened:
      Linux().prepareOpening(
          '/qt/libQt6Core.so.6', '/qt/libQt6AxServer.a',
          '/qt/libQt6Gui.so.6')
    self.assertEqual(opened.call_args_list, [
        mock.call('/qt/libQt6Core.so.6', mode=ctypes.RTLD_GLOBAL),
        mock.call('/qt/libQt6Gui.so.6', mode=ctypes.RTLD_GLOBAL),
    ])

  def test_opening_nothing_opens_nothing(self) -> None:
    """No file handed: nothing is opened."""
    with mock.patch.object(ctypes, 'CDLL') as opened:
      Linux().prepareOpening()
    opened.assert_not_called()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A USUAL QT   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_installer_folders_when_no_qt_opens(self) -> None:
    """When the loader finds no QtCore, the installer's folders alone,
    each with its 'lib', and one with no 'lib' left out; nothing is
    read."""
    with tempfile.TemporaryDirectory() as root:
      newest = os.path.join(root, 'home', 'Qt', '6.12.0', 'gcc_64')
      older = os.path.join(root, 'opt', 'Qt', '6.11.0', 'gcc_64')
      for folder in (newest, older):
        os.makedirs(os.path.join(folder, 'lib'))
      bare = os.path.join(root, 'opt', 'Qt', '6.10.0', 'gcc_64')
      os.makedirs(bare)
      with mock.patch.object(
          Linux, '_findInstallerFolders',
          return_value=(newest, older, bare)) as finder, \
          mock.patch.object(ctypes, 'CDLL', side_effect=OSError('no')), \
          mock.patch('builtins.open') as opened:
        folders = Linux().getUsualQtFolders()
    finder.assert_called_once_with('gcc_64', '~/Qt', '/opt/Qt')
    opened.assert_not_called()
    self.assertEqual(folders, (
        os.path.join(newest, 'lib'), os.path.join(older, 'lib')))

  def test_the_folder_of_the_qt_the_loader_finds(self) -> None:
    """When the loader finds QtCore, its folder, as '/proc/self/maps'
    names it, comes after the installer's; empty lines and lines of
    other files are passed by, and a folder not there is left out."""
    with tempfile.TemporaryDirectory() as root:
      installer = os.path.join(root, 'Qt', '6.12.0', 'gcc_64')
      os.makedirs(os.path.join(installer, 'lib'))
      system = os.path.join(root, 'usr', 'lib')
      os.makedirs(system)
      lines = [
          '7f00-7f10 r-xp 0 08:01 1 /usr/lib/libc.so.6',
          '',
          '7f20-7f30 r-xp 0 08:01 2 %s/libQt6Core.so.6.12.0' % system,
          '7f40-7f50 r-xp 0 08:01 3 /elsewhere/libQt6Core.so.6',
      ]
      with mock.patch.object(
          Linux, '_findInstallerFolders',
          return_value=(installer, os.path.join(root, 'gone'))), \
          mock.patch.object(ctypes, 'CDLL'), \
          mock.patch('builtins.open', self._maps(*lines)):
        folders = Linux().getUsualQtFolders()
    self.assertEqual(folders, (os.path.join(installer, 'lib'), system))

  def test_a_qt_that_opens_but_lies_nowhere_named(self) -> None:
    """When no line of '/proc/self/maps' names QtCore, only the
    installer's folders that are there are given."""
    with tempfile.TemporaryDirectory() as root:
      installer = os.path.join(root, '6.12.0', 'gcc_64')
      os.makedirs(os.path.join(installer, 'lib'))
      lines = ['7f00-7f10 r-xp 0 08:01 1 /usr/lib/libc.so.6']
      with mock.patch.object(
          Linux, '_findInstallerFolders', return_value=(installer,)), \
          mock.patch.object(ctypes, 'CDLL'), \
          mock.patch('builtins.open', self._maps(*lines)):
        folders = Linux().getUsualQtFolders()
    self.assertEqual(folders, (os.path.join(installer, 'lib'),))

  def test_no_search_when_the_installer_holds_qtcore(self) -> None:
    """When a folder of Qt's installer holds QtCore, the system's own
    search is not made: it would open the system's QtCore in this
    Python, and the installer's Qt, the one taken, would be given that
    QtCore when opened. The installer's folders alone come back, and one
    with no 'lib' is left out."""
    with tempfile.TemporaryDirectory() as root:
      empty = os.path.join(root, 'Qt', '6.12.0', 'gcc_64')
      holding = os.path.join(root, 'Qt', '6.11.0', 'gcc_64')
      for folder in (empty, holding):
        os.makedirs(os.path.join(folder, 'lib'))
      open(os.path.join(holding, 'lib', 'libQt6Core.so.6'), 'w').close()
      bare = os.path.join(root, 'Qt', '6.10.0', 'gcc_64')
      os.makedirs(bare)
      with mock.patch.object(
          Linux, '_findInstallerFolders',
          return_value=(empty, holding, bare)), \
          mock.patch.object(ctypes, 'CDLL') as opened:
        folders = Linux().getUsualQtFolders()
    opened.assert_not_called()
    self.assertEqual(folders, (
        os.path.join(empty, 'lib'), os.path.join(holding, 'lib')))

  def test_no_usual_qt_at_all(self) -> None:
    """No installer folder and no Qt the loader finds: nothing."""
    with mock.patch.object(
        Linux, '_findInstallerFolders', return_value=()), \
        mock.patch.object(ctypes, 'CDLL', side_effect=OSError('no')):
      self.assertEqual(Linux().getUsualQtFolders(), ())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  LIBRARIES OUTSIDE QT   # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_names_of_a_shared_object_of_64_bits(self) -> None:
    """What it needs, in its order, and its own name."""
    with tempfile.TemporaryDirectory() as root:
      path = os.path.join(root, 'libQt6Network.so.6')
      self._writeElf(path, ('libzstd.so.1', 'libQt6Core.so.6'),
                     'libQt6Network.so.6')
      self.assertEqual(Linux.readDynamicNames(path), (
          ('libzstd.so.1', 'libQt6Core.so.6'), 'libQt6Network.so.6'))

  def test_the_names_of_a_shared_object_of_32_bits(self) -> None:
    """In the other byte order and with no loaded segment, the table
    is where its address says; with no own name and no end, None."""
    with tempfile.TemporaryDirectory() as root:
      path = os.path.join(root, 'libold.so')
      self._writeElf(path, ('libbrotlidec.so.1',), wide=False, order='>',
                     load=False, end=False)
      self.assertEqual(Linux.readDynamicNames(path),
                       (('libbrotlidec.so.1',), None))

  def test_what_is_no_shared_object_is_refused(self) -> None:
    """A file that is no ELF file, a short one, one with no dynamic
    segment and one with no table of names raise 'ValueError'."""
    with tempfile.TemporaryDirectory() as root:
      text = os.path.join(root, 'text')
      with open(text, 'w') as file:
        file.write('no ELF at all, but long enough')
      short = os.path.join(root, 'short')
      with open(short, 'wb') as file:
        file.write(b'\x7fELF')
      static = os.path.join(root, 'static')
      self._writeElf(static, ('libz.so.1',), dynamic=False)
      bare = os.path.join(root, 'bare')
      self._writeElf(bare, ('libz.so.1',), table=False)
      for path, said in ((text, 'no ELF'), (short, 'no ELF'),
                         (static, 'no dynamic'), (bare, 'no table')):
        with self.subTest(path=path):
          with self.assertRaises(ValueError) as caught:
            Linux.readDynamicNames(path)
          self.assertIn(said, str(caught.exception))

  def test_only_qt_and_the_runtime_need_nothing_opened(self) -> None:
    """A Qt shared object needing only Qt and the runtime of C and
    C++ gives nothing, and is not opened."""
    with tempfile.TemporaryDirectory() as root:
      path = os.path.join(root, 'libQt6Gui.so.6')
      self._writeElf(path, ('libQt6Core.so.6', 'libstdc++.so.6',
                            'libc.so.6', 'ld-linux-x86-64.so.2'))
      with mock.patch.object(ctypes, 'CDLL') as opened:
        self.assertEqual(Linux().readOutsideLibraries(path), ())
    opened.assert_not_called()

  def test_the_libraries_outside_qt_by_their_full_path(self) -> None:
    """The Qt shared object is opened, and each library it needs is
    found among the open files by its own name, in the order it needs
    them; anonymous lines, files that are no shared object, files gone,
    files read twice and libraries not needed are passed by."""
    with tempfile.TemporaryDirectory() as root:
      qtFile = os.path.join(root, 'libQt6Network.so.6')
      self._writeElf(qtFile, ('libzstd.so.1', 'libQt6Core.so.6',
                              'libbrotlidec.so.1', 'libc.so.6'))
      zstd = os.path.join(root, 'libzstd.so.1.5.7')
      self._writeElf(zstd, (), 'libzstd.so.1')
      brotli = os.path.join(root, 'libbrotlidec.so.1.1.0')
      self._writeElf(brotli, (), 'libbrotlidec.so.1')
      other = os.path.join(root, 'libother.so.2')
      self._writeElf(other, (), 'libother.so.2')
      text = os.path.join(root, 'locale-archive')
      with open(text, 'w') as file:
        file.write('no shared object here at all')
      truncated = os.path.join(root, 'libcut.so')
      with open(truncated, 'wb') as file:
        file.write(b'\x7fELF' + bytes((2, 1, 1)) + bytes(9) + b'\0' * 4)
      lines = [
          '7f00-7f10 rw-p 0 00:00 0',
          '7f10-7f20 rw-p 0 00:00 0 [heap]',
          '7f20-7f30 r--p 0 08:01 1 %s' % brotli,
          '7f30-7f40 r-xp 0 08:01 1 %s' % brotli,
          '7f40-7f50 r--p 0 08:01 2 %s' % text,
          '7f50-7f60 r--p 0 08:01 3 %s' % os.path.join(root, 'gone.so'),
          '7f60-7f70 r--p 0 08:01 4 %s' % truncated,
          '7f70-7f80 r--p 0 08:01 5 %s' % other,
          '7f80-7f90 r--p 0 08:01 6 %s' % zstd,
      ]
      with mock.patch.object(ctypes, 'CDLL') as opened, \
          mock.patch('builtins.open', self._maps(*lines)):
        found = Linux().readOutsideLibraries(qtFile)
    opened.assert_called_once_with(qtFile)
    self.assertEqual(found, (zstd, brotli))

  def test_a_library_open_under_no_name_is_refused(self) -> None:
    """A library needed that no open file names itself raises
    'LookupError', naming it."""
    with tempfile.TemporaryDirectory() as root:
      qtFile = os.path.join(root, 'libQt6Core5Compat.so.6')
      self._writeElf(qtFile, ('libicuuc.so.78',))
      with mock.patch.object(ctypes, 'CDLL'), \
          mock.patch('builtins.open', self._maps()):
        with self.assertRaises(LookupError) as caught:
          Linux().readOutsideLibraries(qtFile)
    self.assertIn('libicuuc.so.78', str(caught.exception))
