"""
TestApplication asks the application itself, in a program of its own, and
opens a plugin of Qt. By hand: Charon leaves what is the program to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import glob
import os
import unittest

from worktoy.work_test import BaseTest

from cutienator.QtCore import QLibrary, QLibraryInfo, QPluginLoader
from cutienator.QtCore import QPluginMetaData

from tests.cute.own_program import runProgram

PROGRAM = """
import os, sys
from cutienator.QtCore import *

assert QCoreApplication.instance() is None
assert not QCoreApplication.instanceExists()
assert QCoreApplication.startingUp()
told = []
QCoreApplication.setOrganizationName('Org')
QCoreApplication.setApplicationName('one')

class App(QCoreApplication):
  def notify(self, receiver, event):
    told.append(event.type())
    return super().notify(receiver, event)

app = App(['told', 'a', 'b'])
assert QCoreApplication.instance() is app
assert QCoreApplication.instanceExists()
assert not QCoreApplication.startingUp()
assert not QCoreApplication.closingDown()
assert [*app.arguments()] == ['told', 'a', 'b'], [*app.arguments()]
assert app.applicationPid() == os.getpid()
assert os.path.samefile(app.applicationFilePath(), sys.executable)
assert app.applicationDirPath() == os.path.dirname(app.applicationFilePath())

heard = []
for name in ('organizationName', 'organizationDomain', 'applicationName',
             'applicationVersion'):
  changed = getattr(app, name + 'Changed')
  changed.connect(lambda name=name: heard.append(name))
  setter = getattr(QCoreApplication, 'set' + name[0].upper() + name[1:])
  setter('x.y')
  assert getattr(QCoreApplication, name)() == 'x.y'
  setter('x.y')
assert heard == ['organizationName', 'organizationDomain',
                 'applicationName', 'applicationVersion'], heard

flag = Qt.ApplicationAttribute.AA_DontShowIconsInMenus
assert not QCoreApplication.testAttribute(flag)
QCoreApplication.setAttribute(flag)
assert QCoreApplication.testAttribute(flag)
QCoreApplication.setAttribute(flag, False)
assert not QCoreApplication.testAttribute(flag)

paths = [*QCoreApplication.libraryPaths()]
QCoreApplication.addLibraryPath(os.getcwd())
assert os.path.realpath(os.getcwd()) in [
    os.path.realpath(each) for each in QCoreApplication.libraryPaths()]
QCoreApplication.removeLibraryPath(os.getcwd())
QCoreApplication.setLibraryPaths(QStringList(paths))
assert [*QCoreApplication.libraryPaths()] == paths

class Taker(QObject):
  got = 0
  def event(self, event):
    if event.type() == QEvent.Type.User:
      self.got += 1
      return True
    return super().event(event)

one = Taker()
assert QCoreApplication.sendEvent(one, QEvent(QEvent.Type.User))
assert one.got == 1
QCoreApplication.postEvent(one, QEvent(QEvent.Type.User))
assert one.got == 1
QCoreApplication.sendPostedEvents(one, 0)
assert one.got == 2
QCoreApplication.postEvent(one, QEvent(QEvent.Type.User))
QCoreApplication.processEvents()
assert one.got == 3
QCoreApplication.postEvent(one, QEvent(QEvent.Type.User))
QCoreApplication.removePostedEvents(one)
QCoreApplication.processEvents()
assert one.got == 3
assert QEvent.Type.User in told
assert QCoreApplication.eventDispatcher() is not None

QTimer.singleShot(0, lambda: QCoreApplication.exit(5))
assert app.exec() == 5
QTimer.singleShot(0, QCoreApplication.quit)
assert app.exec() == 0
print('through')
"""


class TestApplication(BaseTest):
  """QCoreApplication and QPluginLoader."""

  def test_whole(self) -> None:
    """Each step of the program is one that would stop it."""
    self.assertEqual(runProgram(PROGRAM).strip(), 'through')

  def test_plugin(self) -> None:
    """One of Qt's own for pictures, looked at, opened and closed."""
    folder = QLibraryInfo.path(QLibraryInfo.LibraryPath.PluginsPath)
    found = [each for each in glob.glob(
        os.path.join(folder, 'imageformats', '*gif*'))
             if QLibrary.isLibrary(each)]
    if not found:
      raise unittest.SkipTest('this Qt has no such plugin')
    path = found[0].replace(os.sep, '/')
    one = QPluginLoader()
    self.assertEqual(one.fileName(), '')
    self.assertFalse(one.load())
    one.setFileName(path)
    self.assertTrue(os.path.samefile(one.fileName(), path))
    told = one.metaData()
    self.assertEqual(told['className'].toString(), 'QGifPlugin')
    self.assertFalse(one.isLoaded())
    self.assertTrue(one.load(), one.errorString())
    self.assertTrue(one.isLoaded())
    made = one.instance()
    self.assertEqual(made.metaObject().className(), 'QGifPlugin')
    self.assertIsInstance(one.loadHints(), QLibrary.LoadHint)
    self.assertTrue(one.unload())
    other = QPluginLoader('no such one')
    self.assertFalse(other.load())
    self.assertIsNone(other.instance())
    self.assertNotEqual(other.errorString(), '')
    self.assertEqual([*QPluginLoader.staticInstances()], [])
    self.assertEqual([*QPluginLoader.staticPlugins()], [])

  def test_data_of_a_plugin(self) -> None:
    """What a plugin says before its data: which processors it is for."""
    self.assertIn(QPluginMetaData.archRequirements(), range(256))
    one = QPluginMetaData()
    self.assertIsInstance(QPluginMetaData(one), QPluginMetaData)
