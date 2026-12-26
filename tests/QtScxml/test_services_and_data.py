"""
TestServicesAndData runs machines of states that invoke others, keep data
and send events later, and lets a program write the data model, the loader
and the service. By hand: Charon makes no machine, as each comes from a
text.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
from typing import Any, List, Tuple
from unittest import SkipTest

from cutienator.cute import Slot
from cutienator.occult import Rituals
from cutienator.QtCore import QBuffer, QByteArray, QCoreApplication
from cutienator.QtCore import QIODevice, QList, QMap, QMetaObject, QObject
from cutienator.QtCore import QVariant
from cutienator.QtScxml import QScxmlCompiler, QScxmlCppDataModel
from cutienator.QtScxml import QScxmlDataModel
from cutienator.QtScxml import QScxmlDynamicScxmlServiceFactory
from cutienator.QtScxml import QScxmlEvent, QScxmlInvokableService
from cutienator.QtScxml import QScxmlInvokableServiceFactory
from cutienator.QtScxml import QScxmlNullDataModel, QScxmlStateMachine
from cutienator.QtScxml import QScxmlStaticScxmlServiceFactory
from cutienator.QtScxml import QScxmlExecutableContent

from tests.cute.own_program import runProgram
from tests.handed_on import HandedOn
from tests.heard_test import HeardTest

HEAD = """<?xml version="1.0"?>
<scxml xmlns="http://www.w3.org/2005/07/scxml" version="1.0" """
LAMP = HEAD + """name="Lamp" initial="off" datamodel="null">
  <state id="off"><transition event="press" target="on"/></state>
  <state id="on"><onentry><log label="lamp" expr="lit"/></onentry>
    <transition event="press" target="off"/>
    <transition event="break" target="broken"/></state>
  <final id="broken"/>
</scxml>"""
OUTER = HEAD + """name="Outer" initial="busy" datamodel="null">
  <state id="busy">
    <invoke type="http://www.w3.org/TR/scxml/" id="inner">
      <content><scxml name="Inner" version="1.0" datamodel="null"
                      initial="one">
        <state id="one"><transition event="go" target="two"/></state>
        <state id="two"><onentry><send event="done" target="#_parent"/>
        </onentry></state></scxml></content></invoke>
    <transition event="done" target="idle"/></state>
  <state id="idle"/>
</scxml>"""
COUNTS = HEAD + """name="Counts" datamodel="ecmascript" initial="a">
  <datamodel><data id="sum" expr="0"/><data id="all" expr="[3, 4, 5]"/>
  </datamodel>
  <state id="a"><onentry>
    <foreach array="all" item="each" index="at">
      <assign location="sum" expr="sum + each"/></foreach>
    <log label="sum" expr="sum"/></onentry></state>
</scxml>"""

CALLS = HEAD + """name="Calls" datamodel="ecmascript" initial="a">
  <datamodel><data id="which" expr="'lamp'"/></datamodel>
  <state id="a"><invoke type="http://www.w3.org/TR/scxml/" id="far"
    srcexpr="'far/' + which + '.scxml'"/></state>
</scxml>"""

#  A program that submits its event, and goes on using it.
TWICE = """
from cutienator.QtCore import QBuffer, QByteArray, QCoreApplication
from cutienator.QtCore import QIODevice
from cutienator.QtScxml import QScxmlEvent, QScxmlStateMachine
import sys
app, device, heard = QCoreApplication([]), QBuffer(), []
device.setData(QByteArray(sys.argv[1].encode()))
device.open(QIODevice.OpenModeFlag.ReadOnly)
one = QScxmlStateMachine.fromData(device, 'one.scxml')
one.connectToEvent('hello', lambda event: heard.append(event.name()))
one.start()
event = QScxmlEvent()
event.setName('hello')
for _ in range(2):
  one.submitEvent(event)
  for _ in range(9):
    app.processEvents()
print(event.name(), heard)
del event
"""


class TestServicesAndData(HeardTest):
  """QScxmlStateMachine and all that belongs to one."""

  @classmethod
  def setUpClass(cls) -> None:
    """A machine runs in an application."""
    super().setUpClass()
    if 'QtScxml' not in Rituals.getInstalledParts():
      raise SkipTest('QtScxml is not installed here')
    cls.app = QCoreApplication.instance() or QCoreApplication(sys.argv[:1])

  def machine(self, text: str) -> QScxmlStateMachine:
    """Reads a machine from memory."""
    device = QBuffer()
    device.setData(QByteArray(text.encode()))
    self.assertTrue(device.open(QIODevice.OpenModeFlag.ReadOnly))
    one = QScxmlStateMachine.fromData(device, 'one.scxml')
    self.assertEqual([each.toString() for each in one.parseErrors()], [])
    return one

  def test_told(self) -> None:
    """A machine tells how it goes on, each change once."""
    one = self.machine(LAMP)
    told = {name: self.listen(getattr(one, name)) for name in (
        'runningChanged', 'initializedChanged', 'finished', 'log',
        'reachedStableState', 'initialValuesChanged')}
    values = QMap[str, QVariant]({'a': QVariant(1)})
    one.setInitialValues(values)
    self.assertEqual(len(told['initialValuesChanged']), 1)
    self.assertEqual(
        told['initialValuesChanged'][0][0]['a'].toInt()[0], 1)
    one.start()
    self.until(lambda: one.isActive('off'))
    self.assertEqual(told['initializedChanged'], [(True,)])
    self.assertEqual(told['runningChanged'], [(True,)])
    names = [*one.stateNames(False)]
    self.assertEqual(names, ['off', 'on', 'broken'])
    self.assertEqual([one.isActive(at) for at in range(3)],
                     [True, False, False])
    self.until(lambda: told['reachedStableState'])
    one.submitEvent('press')
    self.until(lambda: one.isActive('on'))
    self.assertEqual([one.isActive(at) for at in range(3)],
                     [False, True, False])
    #  With no language for expressions the text itself is said.
    self.assertEqual(told['log'], [('lamp', 'lit')])
    self.assertEqual(told['finished'], [])
    one.submitEvent('break')
    self.until(lambda: told['finished'])
    self.assertEqual(told['finished'], [()])
    self.assertEqual(told['runningChanged'], [(True,), (False,)])
    self.assertHeard(one, 'log', ('a', 'b'))
    for name in ('runningChanged', 'initializedChanged'):
      self.assertHeard(one, name, True, False)
    for name in ('finished', 'reachedStableState'):
      self.assertHeard(one, name, ())
    self.assertHeard(one, 'dataModelChanged', one.dataModel())
    del told['initialValuesChanged'][:]
    values['b'] = QVariant(2)
    one.initialValuesChanged.emit(values)
    given, = told['initialValuesChanged'][0]
    self.assertEqual({name: given[name].toInt()[0] for name in given},
                     {'a': 1, 'b': 2})

  def test_slots(self) -> None:
    """A function of an object, named by its text, hears of a state and of
    an event."""

    class Taker(QObject):
      """Notes what comes."""

      notes = ()  # type: Any

      @Slot(bool)
      def takeState(self, isActive: bool) -> None:
        """A state is entered, or left."""
        self.notes += (isActive,)

      @Slot(QScxmlEvent)
      def takeEvent(self, event: Any) -> None:
        """An event came."""
        self.notes += (event.name(),)

    one, taker, kind = self.machine(LAMP), Taker(), 'takeState(bool)'
    self.assertTrue(one.connectToState('on', taker, '1' + kind))
    self.assertTrue(one.connectToEvent(
        'press', taker, '1takeEvent(QScxmlEvent)'))
    one.start()
    self.until(lambda: one.isActive('off'))
    one.submitEvent('press')
    self.until(lambda: one.isActive('on'))
    one.submitEvent('press')
    self.until(lambda: one.isActive('off'))
    self.assertEqual(
        sorted(map(str, taker.notes)), ['False', 'True', 'press', 'press'])
    self.assertLess(taker.notes.index(True), taker.notes.index(False))

  def test_later(self) -> None:
    """An event that is to come later comes, unless it is called back."""
    one = self.machine(LAMP)
    heard = []  # type: List[str]
    for name in ('soon', 'never'):
      one.connectToEvent(name, lambda event: heard.append(event.name()))
    one.start()
    self.until(lambda: one.isActive('off'))
    for name, delay in (('never', 30), ('soon', 60)):
      event = QScxmlEvent()
      event.setName(name)
      event.setSendId('id of %s' % name)
      event.setDelay(delay)
      one.submitEvent(event)
    self.assertEqual(heard, [])
    one.cancelDelayedEvent('id of nobody')
    one.cancelDelayedEvent('id of never')
    self.until(lambda: heard)
    self.assertEqual(heard, ['soon'])

  def test_event_stays_ones_own(self) -> None:
    """An event that was submitted is still the program's own, and may be
    submitted once more."""
    self.putBackLater('MALLOC_PERTURB_')
    #  Has the memory of what was removed written over, where the machine
    #  can: nothing is read out of it by luck.
    os.environ['MALLOC_PERTURB_'] = '165'
    #  Until 2026-12-26 Qt removed the event it was handed, Python used it
    #  on, and the program ended (P363).
    self.assertEqual(
        runProgram(TWICE, LAMP).split('\n')[0], "hello ['hello', 'hello']")

  def test_one_in_another(self) -> None:
    """A state invokes another machine: its service has a name, starts it,
    and takes events."""
    one = self.machine(OUTER)
    told = self.listen(one.invokedServicesChanged)
    self.assertEqual([*one.invokedServices()], [])
    self.assertFalse(one.isDispatchableTarget('#_inner'))
    one.start()
    self.until(lambda: len(one.invokedServices()) == 1)
    service = one.invokedServices()[0]
    self.assertEqual((service.id(), service.name()), ('inner', 'Inner'))
    self.assertIs(service.parentStateMachine(), one)
    self.assertEqual([len(each[0]) for each in told], [1])
    for target, wanted in (
        ('#_inner', True), ('#_internal', True), ('#_parent', False),
        ('#_scxml_%s' % one.sessionId(), True), ('#_nobody', False)):
      with self.subTest(target=target):
        self.assertIs(one.isDispatchableTarget(target), wanted)
    self.assertHeard(one, 'invokedServicesChanged', one.invokedServices())
    event = QScxmlEvent()
    event.setName('go')
    self.assertTrue(one.isActive('busy'))
    #  The machine inside goes on by it, and says to this one that it is
    #  done.
    service.postEvent(event)
    self.until(lambda: one.isActive('idle'))
    self.assertEqual([*one.invokedServices()], [])
    self.assertFalse(one.isDispatchableTarget('#_inner'))

  def test_table(self) -> None:
    """What a machine was made of, and the factory of its service."""
    one = self.machine(OUTER)
    table = one.tableData()
    self.assertEqual(table.name(), 'Outer')
    self.assertIsNotNone(table.stateMachineTable())
    self.assertEqual(table.initialSetup(), -1)
    factory = table.serviceFactory(0)
    self.assertIsInstance(factory, QScxmlInvokableServiceFactory)
    info = factory.invokeInfo()
    self.assertEqual(table.string(info.id), 'inner')
    self.assertEqual([*factory.names()], [])
    self.assertEqual([*factory.parameters()], [])
    service = factory.invoke(one)
    self.assertEqual(service.name(), 'Inner')
    self.assertIs(service.parentStateMachine(), one)
    self.assertTrue(service.start())
    self.assertEqual(service.id(), 'inner')
    self.assertFalse(service.start())
    told, other = self.listen(one.tableDataChanged), self.machine(LAMP)
    one.setTableData(table)
    self.assertEqual(told, [])
    one.setTableData(other.tableData())
    self.assertEqual(len(told), 1)
    self.assertEqual(told[0][0].name(), 'Lamp')
    self.assertEqual(one.tableData().name(), 'Lamp')
    self.assertEqual([*one.stateNames(False)], ['off', 'on', 'broken'])
    one.tableDataChanged.emit(table)
    self.assertEqual(told[1][0].name(), 'Outer')

  def test_counted(self) -> None:
    """A machine with data in JavaScript: an assignment, and one for each of
    a list."""
    one = self.machine(COUNTS)
    if one.dataModel() is None:
      self.skipTest('the data model of JavaScript is not here')
    said, table = self.listen(one.log), one.tableData()
    found = [table.assignmentInfo(at) for at in range(3)]
    self.assertEqual(
        sorted((table.string(each.dest), table.string(each.expr))
               for each in found),
        [('all', '[3, 4, 5]'), ('sum', '0'), ('sum', 'sum + each')])
    loop = table.foreachInfo(0)
    self.assertEqual(
        (table.string(loop.array), table.string(loop.item),
         table.string(loop.index)), ('all', 'each', 'at'))
    self.assertNotEqual(table.initialSetup(), -1)
    one.start()
    self.until(lambda: said)
    self.assertEqual(said, [('sum', '12')])
    model = one.dataModel()
    self.assertTrue(model.hasScxmlProperty('sum'))
    self.assertFalse(model.hasScxmlProperty('none'))
    self.assertEqual(model.scxmlProperty('sum').toDouble()[0], 12.)
    self.assertTrue(model.setScxmlProperty('sum', QVariant(20), 'here'))
    self.assertEqual(model.scxmlProperty('sum').toDouble()[0], 20.)
    event = QScxmlEvent()
    event.setName('told')
    model.setScxmlEvent(event)
    self.assertEqual(
        model.scxmlProperty('_event').toMap()['name'].toString(), 'told')
    #  Set up anew, it begins with what it is handed.
    self.assertTrue(
        model.setup(QMap[str, QVariant]({'sum': QVariant(5)})))
    self.assertEqual(model.scxmlProperty('sum').toDouble()[0], 5.)

  def test_model_that_knows_nothing(self) -> None:
    """The null data model can say a text, and refuses the rest."""
    one = self.machine(LAMP)
    model, table = one.dataModel(), one.tableData()
    self.assertIsInstance(model, QScxmlNullDataModel)
    self.assertIs(model.stateMachine(), one)
    other = QScxmlNullDataModel()
    self.assertIsNone(other.stateMachine())
    other.setStateMachine(one)
    self.assertIs(other.stateMachine(), one)
    said, isGood = model.evaluateToString(0)
    self.assertEqual((said, isGood),
                     (table.string(table.evaluatorInfo(0).expr), True))
    value, isGood = model.evaluateToVariant(0)
    self.assertEqual((value.isValid(), isGood), (False, False))
    self.assertFalse(model.evaluateAssignment(0))
    self.assertFalse(model.evaluateInitialization(0))

    class Body(QScxmlDataModel.ForeachLoopBody):
      """Is never run."""

      count = 0

      def run(self) -> bool:
        """Counts."""
        self.count += 1
        return True

    body = Body()
    self.assertFalse(model.evaluateForeach(0, body))
    self.assertEqual(body.count, 0)

  @staticmethod
  def loader() -> Any:
    """Gives a loader of a program that knows one text."""

    class Loader(QScxmlCompiler.Loader):
      """Notes what it is asked for."""

      asked = ()  # type: Any

      def load(self, name: str, folder: str, errors: Any) -> QByteArray:
        """Gives the text."""
        self.asked += ((name, folder),)
        return QByteArray(LAMP.encode())

    return Loader()

  def test_loader_of_a_program(self) -> None:
    """What a machine names by 'src' a program may bring from anywhere."""
    one, held = self.machine(CALLS), self.loader()
    if one.dataModel() is None:
      self.skipTest('the data model of JavaScript is not here')
    one.setLoader(held)
    one.start()
    self.until(lambda: len(one.invokedServices()) == 1)
    self.assertEqual(held.asked, (('far/lamp.scxml', 'far'),))
    service = one.invokedServices()[0]
    self.assertEqual((service.id(), service.name()), ('far', 'Lamp'))

  def test_loader_changed(self) -> None:
    """A machine tells of another loader, once."""
    one, first, second = self.machine(LAMP), self.loader(), self.loader()
    told = self.listen(one.loaderChanged)
    before = one.loader()
    one.setLoader(first)
    self.assertIs(one.loader(), first)
    one.setLoader(first)
    one.setLoader(second)
    self.assertIs(one.loader(), second)
    self.assertEqual(told, [(first,), (second,)])
    self.assertHeard(one, 'loaderChanged', first)
    self.assertIsNot(before, first)
    one.setLoader(None)

  def test_model_of_a_program(self) -> None:
    """A data model of a program: what it does not write itself, Qt answers
    with no."""
    names = ('setup', 'evaluateAssignment', 'evaluateInitialization',
             'evaluateForeach', 'scxmlProperty', 'hasScxmlProperty',
             'setScxmlProperty')

    class Base(QScxmlCppDataModel):
      """Writes what Qt leaves open."""

      def evaluateToString(self, number: int) -> Tuple[str, bool]:
        """A text."""
        return 'text %d' % number, True

      def evaluateToBool(self, number: int) -> Tuple[bool, bool]:
        """Yes."""
        return True, True

      def evaluateToVariant(self, number: int) -> Tuple[QVariant, bool]:
        """A number."""
        return QVariant(number), True

      def evaluateToVoid(self, number: int) -> bool:
        """Done."""
        return True

    own = HandedOn.handingOn(Base, *names)
    model, one = own(), QScxmlStateMachine(
        QMetaObject.staticMetaObject(QScxmlStateMachine))
    told, heard = self.listen(one.dataModelChanged), self.listen(
        model.stateMachineChanged)
    self.assertIsNone(one.dataModel())
    one.setDataModel(model)
    self.assertIs(one.dataModel(), model)
    self.assertIs(model.stateMachine(), one)
    #  The first one stays.
    one.setDataModel(QScxmlNullDataModel())
    self.assertIs(one.dataModel(), model)
    self.assertEqual((told, heard), ([(model,)], [(one,)]))
    self.assertHeard(model, 'stateMachineChanged', one)
    self.assertFalse(model.evaluateAssignment(0))
    self.assertFalse(model.evaluateInitialization(0))
    self.assertFalse(model.evaluateForeach(0, None))
    self.assertFalse(model.hasScxmlProperty('a'))
    self.assertFalse(model.scxmlProperty('a').isValid())
    self.assertFalse(model.setScxmlProperty('a', QVariant(1), 'here'))
    self.assertTrue(model.setup(QMap[str, QVariant]()))
    self.assertEqual({*own.taken}, {*names})
    event = QScxmlEvent()
    event.setName('told')
    model.setScxmlEvent(event)
    self.assertEqual(model.scxmlEvent().name(), 'told')
    #  An event without a name does not take its place.
    model.setScxmlEvent(QScxmlEvent())
    self.assertEqual(model.scxmlEvent().name(), 'told')
    one.setTableData(self.keep(self.machine(LAMP)).tableData())
    self.assertFalse(model.inState('off'))
    self.assertTrue(one.init())
    del own.taken[:]
    one.start()
    self.until(lambda: one.isActive('off'))
    self.assertTrue(model.inState('off'))
    self.assertFalse(model.inState('on'))

  def keep(self, one: Any) -> Any:
    """Keeps an object until the test is over."""
    self.addCleanup(lambda: one)
    return one

  def test_service_of_a_program(self) -> None:
    """A service of a program, and a factory of one."""

    class Service(QScxmlInvokableService):
      """Notes what comes."""

      notes = ()  # type: Any

      def start(self) -> bool:
        """Starts."""
        self.notes += ('start',)
        return True

      def id(self) -> str:
        """Which it is."""
        return 'mine'

      def name(self) -> str:
        """Its name."""
        return 'Mine'

      def postEvent(self, event: Any) -> None:
        """An event came."""
        self.notes += (event.name(),)

    class Factory(QScxmlInvokableServiceFactory):
      """Makes them."""

      def invoke(self, parent: Any) -> Any:
        """Makes one."""
        return Service(parent, self)

    info = QScxmlExecutableContent.InvokeInfo()
    info.id = 3
    part = QScxmlExecutableContent.ParameterInfo()
    part.name = 7
    parts = QList[QScxmlExecutableContent.ParameterInfo]([part])
    machine = self.machine(LAMP)
    one = Factory(info, QList[int]([4, 5]), parts)
    self.assertEqual(one.invokeInfo().id, 3)
    self.assertEqual([*one.names()], [4, 5])
    self.assertEqual([each.name for each in one.parameters()], [7])
    service = one.invoke(machine)
    self.assertIs(service.parentStateMachine(), machine)
    self.assertIs(service.parent(), one)
    self.assertEqual((service.id(), service.name()), ('mine', 'Mine'))
    self.assertTrue(service.start())
    event = QScxmlEvent()
    event.setName('go')
    service.postEvent(event)
    self.assertEqual(service.notes, ('start', 'go'))

  def test_factories_of_qt(self) -> None:
    """Qt's factory for a text has the loader bring it, by the name the
    machine reckons, and makes a machine of it; so does that of a program
    which hands it on."""
    machine, held = self.machine(CALLS), self.loader()
    if machine.dataModel() is None:
      self.skipTest('the data model of JavaScript is not here')
    machine.setLoader(held)
    self.assertTrue(machine.init())
    info = machine.tableData().serviceFactory(0).invokeInfo()
    names = QList[int]([4])
    parts = QList[QScxmlExecutableContent.ParameterInfo]()
    base = QScxmlDynamicScxmlServiceFactory
    own = HandedOn.handingOn(base, 'invoke')
    for make in (base, own):
      with self.subTest(make=make.__name__):
        held.asked = ()
        one = make(info, names, parts)
        self.assertEqual([*one.names()], [4])
        service = one.invoke(machine)
        self.assertEqual(held.asked, (('far/lamp.scxml', 'far'),))
        self.assertEqual(service.name(), 'Lamp')
        self.assertIs(service.parentStateMachine(), machine)
        self.assertIs(service.parent(), one)
    self.assertEqual(own.taken, ['invoke'])

  def test_factory_of_a_class(self) -> None:
    """Qt's factory for a class of machines makes none of a class that is
    no machine. Of one that is, only a class written by 'qscxmlc' can be
    made so."""
    info = QScxmlExecutableContent.InvokeInfo()
    info.expr = -1
    base, machine = QScxmlStaticScxmlServiceFactory, self.machine(LAMP)
    own = HandedOn.handingOn(base, 'invoke')
    for make in (base, own):
      one = make(QMetaObject.staticMetaObject(QObject), info,
                 QList[int]([4]),
                 QList[QScxmlExecutableContent.ParameterInfo]())
      self.assertEqual([*one.names()], [4])
      self.assertIsNone(one.invoke(machine))
    self.assertEqual(own.taken, ['invoke'])
