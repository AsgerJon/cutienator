"""
TestModelsAsked asks a data model of a program what a machine of states asks
of it, through C++, and has the factories Qt makes for a machine start what
they are for. By hand: Charon makes no machine, as each comes from a text.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import os
import subprocess
import sys
import tempfile
from typing import Any
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QBuffer, QByteArray, QCoreApplication
from cutienator.QtCore import QEvent, QIODevice, QLibraryInfo, QList
from cutienator.QtCore import QMap, QMetaObject, QObject, QVariant

from tests.asked_through_qt import AskedThroughQt
from tests.called_by_name import asQts, written
from tests.charon_test import CharonTest
from tests.compiled_cpp import compiled

if 'QtScxml' not in Rituals.getInstalledParts():
  raise SkipTest('QtScxml is not installed here')

from cutienator.QtScxml import QScxmlCompiler, QScxmlCppDataModel
from cutienator.QtScxml import QScxmlDataModel
from cutienator.QtScxml import QScxmlDynamicScxmlServiceFactory
from cutienator.QtScxml import QScxmlExecutableContent, QScxmlStateMachine
from cutienator.QtScxml import QScxmlStaticScxmlServiceFactory

HEAD = """<?xml version="1.0"?>
<scxml xmlns="http://www.w3.org/2005/07/scxml" version="1.0" """
LAMP = HEAD + """name="Lamp" initial="off" datamodel="null">
  <state id="off"><transition event="press" target="on"/></state>
  <state id="on"/>
</scxml>"""
CALLS = HEAD + """name="Calls" datamodel="ecmascript" initial="a">
  <state id="a"><invoke type="http://www.w3.org/TR/scxml/" id="far"
    srcexpr="'far/lamp.scxml'"/></state>
</scxml>"""
PART = QScxmlExecutableContent.ParameterInfo
#  What 'qscxmlc' writes of a text, and the way to its class.
WRITTEN = """
#include "lamp.cpp"
extern "C" Q_DECL_EXPORT const void *meta_of_lamp() {
  return &Lamp::staticMetaObject;
}
"""


def same(one: Any) -> Any:
  """Gives what is compared of a thing: of a map its words, of a value what
  is in it, and all else as it is."""
  if isinstance(one, QVariant):
    return one.value() if one.isValid() else None
  if type(one).__name__.startswith('QMap'):
    return {name: one[name].value() for name in one.keys()}
  return one


class Body(QScxmlDataModel.ForeachLoopBody):
  """What is done for each of a list."""

  count = 0

  def run(self) -> bool:
    """Counts."""
    self.count += 1
    return True


class Loader(QScxmlCompiler.Loader):
  """Knows one text."""

  asked = ()  # type: Any

  def load(self, name: str, folder: str, errors: Any) -> QByteArray:
    """Gives it."""
    self.asked += ((name, folder),)
    return QByteArray(LAMP.encode())


class TestModelsAsked(AskedThroughQt, CharonTest):
  """QScxmlCppDataModel and the factories of services."""

  @classmethod
  def setUpClass(cls) -> None:
    """A machine runs in an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication(sys.argv[:1])

  def machine(self, text: str) -> QScxmlStateMachine:
    """Reads a machine from memory."""
    device = QBuffer()
    device.setData(QByteArray(text.encode()))
    self.assertTrue(device.open(QIODevice.OpenModeFlag.ReadOnly))
    one = QScxmlStateMachine.fromData(device, 'one.scxml')
    self.assertEqual([each.toString() for each in one.parseErrors()], [])
    return one

  def test_model_of_a_program(self) -> None:
    """Each question comes with the number of what is asked, or the name,
    and the answer goes back."""
    words, body = QMap[str, QVariant]({'a': QVariant(1)}), Body()
    self.assertAsked(
        QScxmlCppDataModel,
        ('setup', (words,), True), ('setup', (words,), False),
        ('evaluateAssignment', (3,), True),
        ('evaluateAssignment', (4,), False),
        ('evaluateInitialization', (5,), True),
        ('evaluateInitialization', (6,), False),
        ('evaluateForeach', (7, body), True),
        ('evaluateForeach', (8, None), False),
        ('scxmlProperty', ('sum',), QVariant(12)),
        ('scxmlProperty', ('none',), QVariant()),
        ('hasScxmlProperty', ('sum',), True),
        ('hasScxmlProperty', ('none',), False),
        ('setScxmlProperty', ('sum', QVariant(5), 'here'), True),
        ('setScxmlProperty', ('none', QVariant('x'), 'there'), False),
        look=same)
    self.assertEqual(body.count, 0)

  def test_model_as_qt_has_it(self) -> None:
    """What a program leaves out Qt answers: it is ready, and has no data
    a name could stand for."""
    base, body = QScxmlCppDataModel, Body()
    one = written(base)()
    one.setStateMachine(self.keep(self.machine(LAMP)))
    with asQts(one):
      self.assertIs(base.setup(one, QMap[str, QVariant]()), True)
      self.assertIs(base.evaluateAssignment(one, 0), False)
      self.assertIs(base.evaluateInitialization(one, 0), False)
      self.assertIs(base.evaluateForeach(one, 0, body), False)
      self.assertFalse(base.scxmlProperty(one, 'a').isValid())
      self.assertIs(base.hasScxmlProperty(one, 'a'), False)
      self.assertIs(
          base.setScxmlProperty(one, 'a', QVariant(1), 'here'), False)
    self.assertEqual((body.count, type(one).heard), (0, []))

  def keep(self, one: Any) -> Any:
    """Keeps an object until the test is over."""
    self.addCleanup(lambda: one)
    return one

  def test_factory_of_a_text(self) -> None:
    """The factory Qt made for a machine, and one that passes for it, have
    the loader bring the text the machine names, and make a machine of
    it."""
    machine, held = self.machine(CALLS), Loader()
    if machine.dataModel() is None:
      self.skipTest('the data model of JavaScript is not here')
    machine.setLoader(held)
    self.assertTrue(machine.init())
    first = machine.tableData().serviceFactory(0)
    self.assertFalse(first.uglySide.isOurs())
    second = QScxmlDynamicScxmlServiceFactory(
        first.invokeInfo(), QList[int](), QList[PART]())
    self.takeForQts(second)
    for number, one in enumerate((first, second)):
      with self.subTest(number=number):
        held.asked = ()
        service = one.invoke(machine)
        self.assertEqual(held.asked, (('far/lamp.scxml', 'far'),))
        self.assertEqual(service.name(), 'Lamp')
        self.assertIs(service.parentStateMachine(), machine)
        self.assertIs(service.parent(), one)

  def test_factory_of_a_class(self) -> None:
    """The factory for a class of machines makes none of a class that is no
    machine, nor of one 'qscxmlc' has not written."""
    machine, info = self.machine(LAMP), QScxmlExecutableContent.InvokeInfo()
    info.expr = -1
    for kind in (QObject, QScxmlStateMachine):
      with self.subTest(kind=kind.__name__):
        one = QScxmlStaticScxmlServiceFactory(
            QMetaObject.staticMetaObject(kind), info, QList[int]([4]),
            QList[PART]())
        self.takeForQts(one)
        self.assertEqual([*one.names()], [4])
        self.assertIsNone(one.invoke(machine))
        self.assertEqual([*machine.invokedServices()], [])

  def test_factory_of_a_written_class(self) -> None:
    """Of a class 'qscxmlc' has written the factory makes a machine of its
    own each time, for the machine that asks."""
    place = QLibraryInfo.LibraryPath.LibraryExecutablesPath
    writer = os.path.join(QLibraryInfo.path(place), 'qscxmlc')
    if not os.path.isfile(writer):
      self.skipTest('the compiler of machines is not here')
    folder = tempfile.TemporaryDirectory()
    self.addCleanup(folder.cleanup)
    text = os.path.join(folder.name, 'lamp.scxml')
    with open(text, 'w', encoding='utf-8') as file:
      file.write(LAMP)
    subprocess.run([writer, text], cwd=folder.name, check=True,
                   stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    library = compiled(WRITTEN, folder.name, 'QtScxml')
    library.meta_of_lamp.restype = ctypes.c_void_p
    kind = QMetaObject._cuteAt(library.meta_of_lamp())
    self.assertEqual(kind.className(), 'Lamp')
    machine, info = self.machine(LAMP), QScxmlExecutableContent.InvokeInfo()
    info.expr = -1
    one = QScxmlStaticScxmlServiceFactory(
        kind, info, QList[int](), QList[PART]())
    self.takeForQts(one)
    for _ in range(2):
      service = one.invoke(machine)
      self.assertEqual(service.name(), 'Lamp')
      self.assertIs(service.parentStateMachine(), machine)
      self.assertIs(service.parent(), one)
      own, = [each for each in one.children()
              if isinstance(each, QScxmlStateMachine)]
      self.assertEqual(own.metaObject().className(), 'Lamp')
      #  The machine is the factory's and the service's: a machine that is
      #  done with a service deletes it first, and so has this one to.
      service.deleteLater()
      QCoreApplication.sendPostedEvents(
          service, QEvent.Type.DeferredDelete.value)
      self.assertEqual([*one.children()], [])
