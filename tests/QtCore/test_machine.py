"""
TestMachine asks what Qt tells of the machine, and holds it against what
Python knows of it. By hand: Charon leaves an answer that is another one on
each machine to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import platform
import shutil
import sys
import unittest
from pathlib import Path

from cutienator.QtCore import QLibrary, QLibraryInfo, QStandardPaths
from cutienator.QtCore import QStringList, QSysInfo, qVersion

from tests.in_folder import InFolder

PLACE = QStandardPaths.StandardLocation
ON_LINUX = sys.platform.startswith('linux')


class TestMachine(InFolder):
  """QSysInfo, QStandardPaths, QLibraryInfo and QLibrary."""

  def test_system(self) -> None:
    """Its name, its version and its processor."""
    kernel = {'linux': 'linux', 'darwin': 'darwin', 'win32': 'winnt'}
    if sys.platform in kernel:
      self.assertEqual(QSysInfo.kernelType(), kernel[sys.platform])
    if os.name == 'posix':
      self.assertEqual(QSysInfo.kernelVersion(), platform.release())
    self.assertEqual(QSysInfo.machineHostName().partition('.')[0].lower(),
                     platform.node().partition('.')[0].lower())
    names = {'x86_64': 'x86_64', 'AMD64': 'x86_64', 'arm64': 'arm64',
             'aarch64': 'arm64'}
    if platform.machine() in names:
      self.assertEqual(
          QSysInfo.currentCpuArchitecture(), names[platform.machine()])
    self.assertTrue(QSysInfo.buildAbi().startswith(
        QSysInfo.buildCpuArchitecture()))
    for ask in (QSysInfo.productType, QSysInfo.productVersion,
                QSysInfo.prettyProductName):
      self.assertIsInstance(ask(), str)
    if ON_LINUX and os.path.exists('/etc/machine-id'):
      with open('/etc/machine-id', 'rb') as file:
        self.assertEqual(bytes(QSysInfo.machineUniqueId()),
                         file.read().strip())
      with open('/proc/sys/kernel/random/boot_id', 'rb') as file:
        self.assertEqual(bytes(QSysInfo.bootUniqueId()), file.read().strip())

  def test_places(self) -> None:
    """Where programs put what they write."""
    home = QStandardPaths.writableLocation(PLACE.HomeLocation)
    self.assertEqual(Path(home), Path.home())
    self.assertEqual(
        [*QStandardPaths.standardLocations(PLACE.HomeLocation)][0], home)
    for place in PLACE:
      with self.subTest(place=place.name):
        self.assertNotEqual(QStandardPaths.displayName(place), '')
        first = QStandardPaths.writableLocation(place)
        if first:
          self.assertIn(first, [*QStandardPaths.standardLocations(place)])
    self.assertFalse(QStandardPaths.isTestModeEnabled())
    before = QStandardPaths.writableLocation(PLACE.GenericConfigLocation)
    QStandardPaths.setTestModeEnabled(True)
    self.addCleanup(QStandardPaths.setTestModeEnabled, False)
    self.assertTrue(QStandardPaths.isTestModeEnabled())
    self.assertNotEqual(
        QStandardPaths.writableLocation(PLACE.GenericConfigLocation), before)

  def test_found(self) -> None:
    """A program on the path, and a file in one of the places."""
    name = os.path.basename(sys.executable)
    folder = os.path.dirname(sys.executable)
    found = QStandardPaths.findExecutable(name, QStringList([folder]))
    self.assertTrue(os.path.samefile(found, sys.executable))
    self.assertEqual(QStandardPaths.findExecutable('no such one'), '')
    known = shutil.which('git')
    if known is not None and os.name == 'posix':
      self.assertTrue(os.path.samefile(
          QStandardPaths.findExecutable('git'), known))
    self.write('told.txt', b'abc')
    held = os.environ.get('XDG_DATA_HOME', None)
    if ON_LINUX:
      os.environ['XDG_DATA_HOME'] = self.folder
      try:
        place = PLACE.GenericDataLocation
        self.assertEqual(QStandardPaths.locate(place, 'told.txt'),
                         '%s/told.txt' % self.folder)
        self.assertEqual([*QStandardPaths.locateAll(place, 'told.txt')],
                         ['%s/told.txt' % self.folder])
        self.assertEqual(QStandardPaths.locate(
            place, 'told.txt',
            QStandardPaths.LocateOption.LocateDirectory), '')
      finally:
        del os.environ['XDG_DATA_HOME']
        if held is not None:
          os.environ['XDG_DATA_HOME'] = held

  def test_of_qt(self) -> None:
    """Its version, and where its own files lie."""
    self.assertEqual(QLibraryInfo.version().toString(), qVersion())
    self.assertIn(qVersion(), QLibraryInfo.build())
    self.assertTrue(QLibraryInfo.isSharedBuild())
    self.assertFalse(QLibraryInfo.isDebugBuild())
    place = QLibraryInfo.LibraryPath.PluginsPath
    path = QLibraryInfo.path(place)
    self.assertTrue(os.path.isdir(path))
    self.assertIn(path, [*QLibraryInfo.paths(place)])
    self.assertEqual(QLibraryInfo.location(place), path)
    self.assertEqual(
        [*QLibraryInfo.platformPluginArguments('offscreen')], [])

  @unittest.skipUnless(ON_LINUX, 'a library every machine of Linux has')
  def test_library(self) -> None:
    """One is opened, asked for a function and closed."""
    one = QLibrary('m', 6)
    self.assertFalse(one.isLoaded())
    self.assertTrue(one.load(), one.errorString())
    self.assertTrue(one.isLoaded())
    self.assertTrue(one.fileName().endswith('libm.so.6'))
    self.assertGreater(one.resolve('cos'), 0)
    self.assertIsNone(one.resolve('no_such_function'))
    self.assertTrue(one.unload())
    self.assertFalse(one.isLoaded())
    #  This one stays open, for the function that was found.
    self.assertEqual(QLibrary.resolve('m', 6, 'cos'), one.resolve('cos'))
    self.assertFalse(one.unload())
    other = QLibrary('%s/none' % self.folder)
    self.assertFalse(other.load())
    self.assertNotEqual(other.errorString(), '')
    #  How a library is opened is settled as it is opened first.
    other.setLoadHints(QLibrary.LoadHint.ResolveAllSymbolsHint)
    self.assertEqual(
        other.loadHints(), QLibrary.LoadHint.ResolveAllSymbolsHint)
    other.setFileNameAndVersion('m', '6')
    self.assertTrue(other.load())
    self.assertTrue(QLibrary.isLibrary('a.so.3'))
    self.assertFalse(QLibrary.isLibrary('a.txt'))
