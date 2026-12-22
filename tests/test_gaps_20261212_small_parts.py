"""
TestGaps20261212SmallParts tests the gap items of group 'small_parts' of
tmp/keep/stubs/gap_items_20261212.tsv, covered by hand on 2026-12-12: the
constructors and the functions Qt declares private and '= 0' of
QAbstractCameraController, ThreadEngineBase and QAbstractProtobufSerializer;
'copyValuesFrom' of Q3DObject and three creating functions of
QGeoServiceProviderFactory a class of Python writes; the functions taking
an enum or flags by reference, on the rituals RitualGenerator writes,
handed the address of a C number; 'reselect' of the virtual keyboard;
'parseSatelliteInfoFromNmea'; the move constructor of QHttpServerResponder
and 'QHttpServerResponse.fromFile'; 'QAudioBuffer.constData';
'QOcspResponse.responder'; three functions of QJSManagedValue giving a
QJSManagedValue; the two lists an EventFilter of OPC UA gives by
reference; and QCanvasBrush(customBrush). Since the review of the day:
Qt's own classes built on QAbstractCameraController and
QAbstractProtobufSerializer are made, a serializer of Python is Python's
own until a shared pointer takes it, and the routing and place engines a
class of Python gives are called live. For the items that stay stubs,
or functions Qt calls that stay left out, it checks each says why and the
road. They run against the real target files. Where a check stands on a
ritual or a Cute++ class the target files here do not have yet, or on a
part of Qt not installed here, it is skipped, saying so: the four
horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import gc
import os
import re
import sys
import tempfile
import threading
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List

#  What the tests hold until the process ends: objects Qt may still call.
_KEPT = []  # type: List[Any]

#  The start of what 'Rituals' raises for a ritual the target files here
#  do not offer: of a part not installed here, of a target file not built
#  here or built before its ritual file last changed, or between Qt's own
#  '#if' lines that do not hold here. A stub, a ritual no sigil file
#  lists, or one Summon left out of a target file, as the compiler or the
#  linker refused it, says otherwise, and fails the test.
_NOT_HERE = re.compile(
    r"The ritual 'ritual_\w+' (calls a function the Qt of this machine "
    r"does not have|cannot be called on this machine|is not offered by)")


def _app() -> Any:
  """Gives the application of the tests, made once: a QApplication when
  none is made yet."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtWidgets import QApplication
    found = QApplication(sys.argv[:1])
  return found


def _addressOf(cuteSide: Any) -> int:
  """Gives the address of the C++ object of a cute object."""
  return cuteSide.uglySide.getAddress()


class TestGaps20261212SmallParts(BaseTest):
  """The gap items of group 'small_parts'."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  @staticmethod
  def _isNotHere(missing: NotImplementedError) -> bool:
    """Says whether 'missing' is what 'Rituals' raises for a ritual it
    cannot call on this machine, and not what a stub raises."""
    return _NOT_HERE.match(str(missing)) is not None

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet, or on a library of Qt
    this machine has not. A stub raising NotImplementedError fails it."""
    try:
      return call()
    except NotImplementedError as missing:
      if not self._isNotHere(missing):
        raise
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:160])
    except OSError as missing:
      self.skipTest('a library of Qt the target file needs is not '
                    'installed here: %s' % str(missing)[:160])

  def _skipIfBuiltBefore(self, partName: str, stem: str) -> None:
    """Skips the test where the target file of the part was built before
    the ritual file of 'stem' last changed: the Cute++ class it holds is
    the one before the hand work of 2026-12-12."""
    from cutienator.occult import Rituals
    target = Rituals.getTargetFile(partName)
    for ritualFile in Rituals.getPartRitualFiles(partName):
      if os.path.basename(ritualFile) != '%s.cpp' % stem:
        continue
      if not os.path.exists(target) or os.path.getmtime(
          target) < os.path.getmtime(ritualFile):
        self.skipTest(
            "needs the target files of the next four horsemen run: '%s' "
            "was built before '%s' last changed" % (target, ritualFile))
      return
    self.fail('%s has no ritual file %s.cpp' % (partName, stem))

  def _skipWithoutWidgets(self) -> None:
    """Skips the test where the application is no QApplication."""
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtWidgets import QApplication
    if not isinstance(QCoreApplication.instance(), QApplication):
      self.skipTest('a widget needs a QApplication, and another '
                    'application was made before these tests')

  @staticmethod
  def _callTaken(programClass: type, base: type, name: str,
                 *handed: Any) -> int:
    """Calls the function of C that C++ calls in the place of 'name' of
    an object of 'programClass', as the Cute++ class calls it, with what
    C++ hands it; gives what it wrote into the place telling whether the
    call was taken, 1 or 0."""
    key, gives, takes = base.__dict__['__virtual_functions__'][name][0]
    call = programClass._getTakenCall(key, name, gives, takes)
    taken = ctypes.c_int(0)
    call(*handed, ctypes.pointer(taken))
    return taken.value

  def _assertRoad(self, owner: type, name: str, spelled: str) -> None:
    """A stub that stays raises NotImplementedError naming it, and its
    docstring says why and the road."""
    function = owner.__dict__[name]
    function = getattr(function, '__func__', function)
    self.assertIn('road', (function.__doc__ or '').lower())
    with self.assertRaises(NotImplementedError) as caught:
      function()
    self.assertIn("'%s.%s'" % (spelled, name), str(caught.exception))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Abstract classes whose private functions Python writes  # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_camera_controller(self) -> None:
    """QAbstractCameraController(parent) and 'moveCamera', which Qt
    declares private and '= 0': worktoy refuses a class leaving it
    unwritten; one writing it is made, of the Cute++ class, and the
    function C++ calls hands it the InputState and the seconds."""
    from worktoy.waitaminute.meta import MissingImplementation
    from cutienator import Qt3DExtras
    Controller = Qt3DExtras.QAbstractCameraController
    self.assertNotIn('__virtual_left_out__', Controller.__dict__)
    self.assertIn('moveCamera', Controller.__dict__['__virtual_functions__'])
    with self.assertRaises(MissingImplementation):
      Controller()

    class Lazy(Controller):
      """Writes nothing."""

    with self.assertRaises(MissingImplementation):
      Lazy()
    seen = []  # type: List[Any]

    class Camera(Controller):
      """Notes each frame."""

      def moveCamera(self, state: Any, dt: float) -> None:
        """Notes the state and the seconds."""
        seen.append((state.rxAxisValue, state.altKeyActive, dt))

    camera = self._orSkip(Camera)
    _KEPT.append(camera)
    self.assertTrue(camera.uglySide.isOurs())
    state = Controller.InputState()
    state.rxAxisValue = 0.5
    state.altKeyActive = True
    taken = self._callTaken(
        Camera, Controller, 'moveCamera', _addressOf(camera),
        _addressOf(state), 0.25)
    self.assertEqual(taken, 1)
    self.assertEqual(seen, [(0.5, True, 0.25)])

  def test_qt_own_subclasses_made(self) -> None:
    """QOrbitCameraController, QFirstPersonCameraController,
    QProtobufSerializer and QProtobufJsonSerializer, where Qt writes the
    private abstract methods of their base itself, are made: worktoy
    refuses none of them with MissingImplementation."""
    from cutienator import Qt3DExtras
    from cutienator.QtProtobuf import (QProtobufJsonSerializer,
                                       QProtobufSerializer)
    notHere = []  # type: List[str]
    for made in (Qt3DExtras.QOrbitCameraController,
                 Qt3DExtras.QFirstPersonCameraController,
                 QProtobufSerializer, QProtobufJsonSerializer):
      try:
        one = made()
        _KEPT.append(one)
        self.assertIsNotNone(one.uglySide.getAddress())
      except NotImplementedError as missing:
        if not self._isNotHere(missing):
          raise
        notHere.append('%s: %s' % (made.__name__, str(missing)[:160]))
    if notHere:
      self.skipTest('none refused; not made on this machine, by what '
                    'Rituals says of each: %s' % '; '.join(notHere))

  def test_thread_engine_base(self) -> None:
    """ThreadEngineBase(pool) and 'asynchronousFinish', which Qt declares
    private and '= 0': refused unwritten; written, Qt calls it in the
    pool thread that ends last, where the engine has a future
    interface, and runs 'threadFunction' as the class wrote it."""
    from worktoy.waitaminute.meta import MissingImplementation
    from cutienator import QtConcurrent
    from cutienator.QtCore import QFutureInterfaceBase, QThreadPool
    Engine = QtConcurrent.ThreadEngineBase
    with self.assertRaises(MissingImplementation):
      Engine(None)

    class Lazy(Engine):
      """Writes nothing."""

    with self.assertRaises(MissingImplementation):
      Lazy(None)
    calls = []  # type: List[Any]
    finished = threading.Event()

    class Busy(Engine):
      """Runs one step and notes where Qt calls it."""

      def threadFunction(self) -> Any:
        """One step, and done."""
        calls.append(('step', threading.get_ident()))
        return QtConcurrent.ThreadFunctionResult.ThreadFinished

      def asynchronousFinish(self) -> None:
        """Notes the end."""
        calls.append(('finish', threading.get_ident()))
        finished.set()

    pool = QThreadPool()
    #  Qt starts the engine in every thread the pool may run, each
    #  taking a step: one thread, so that the steps can be counted.
    pool.setMaxThreadCount(1)
    engine = self._orSkip(lambda: Busy(pool))
    _KEPT.extend((engine, pool))
    self._orSkip(lambda: _addressOf(engine))
    self.assertTrue(engine.uglySide.isOurs())
    engine.startSingleThreaded()
    self.assertEqual([one for one, _ in calls], ['step'])
    interface = QFutureInterfaceBase()
    _KEPT.append(interface)
    engine.futureInterface = interface
    engine.startThread()
    self.assertTrue(finished.wait(10))
    pool.waitForDone(-1)
    self.assertEqual([one for one, _ in calls], ['step', 'step', 'finish'])
    self.assertNotEqual(calls[2][1], threading.get_ident())
    self.assertEqual(calls[1][1], calls[2][1])

  def test_protobuf_serializer(self) -> None:
    """QAbstractProtobufSerializer() and 'serializeMessage' and
    'deserializeMessage', which Qt declares private and '= 0': refused
    while any of the four abstract methods is unwritten; written, Qt's
    'serialize' calls what the class wrote."""
    from worktoy.waitaminute.meta import MissingImplementation
    from cutienator.QtCore import QByteArray, QHash
    from cutienator.QtProtobuf import (QAbstractProtobufSerializer,
                                       QProtobufRepeatedIterator)
    Serializer = QAbstractProtobufSerializer
    with self.assertRaises(MissingImplementation):
      Serializer()

    class Half(Serializer):
      """Writes the two public ones alone."""

      def lastError(self) -> Any:
        """No error."""
        return Serializer.Error.NULL

      def lastErrorString(self) -> str:
        """No error."""
        return ''

    with self.assertRaises(MissingImplementation):
      Half()
    seen = []  # type: List[Any]

    class Whole(Half):
      """Writes all four."""

      def serializeMessage(self, message: Any) -> Any:
        """Notes the message and gives two bytes."""
        seen.append(('out', message))
        return QByteArray(b'\x08\x01')

      def deserializeMessage(self, message: Any, data: Any) -> bool:
        """Notes the message and the bytes."""
        seen.append(('in', message, bytes(data.toByteArray())))
        return True

    serializer = self._orSkip(Whole)
    _KEPT.append(serializer)
    self.assertTrue(serializer.uglySide.isOurs())
    self.assertTrue(serializer.uglySide.isOwned())
    iterator = QProtobufRepeatedIterator.fromHash(QHash[int, str]())
    message = iterator.addNext()
    _KEPT.extend((iterator, message))
    given = serializer.serialize(message)
    self.assertEqual(bytes(given), b'\x08\x01')
    self.assertEqual(seen[0][0], 'out')
    self.assertEqual(_addressOf(seen[0][1]), _addressOf(message))
    from cutienator.QtCore import QByteArrayView
    view = QByteArrayView()
    taken = self._callTaken(
        Whole, Serializer, 'deserializeMessage', _addressOf(serializer),
        _addressOf(message), _addressOf(view))
    self.assertEqual(taken, 1)
    self.assertEqual(seen[1][0], 'in')
    self.assertEqual(seen[1][2], b'')
    #  A shared pointer takes the serializer over: Python owns it no more,
    #  and the format gives back the very cute object.
    from cutienator.QtGrpc import QGrpcSerializationFormat
    shared = Whole()
    _KEPT.append(shared)
    formatted = self._orSkip(
        lambda: QGrpcSerializationFormat(QByteArrayView(), shared))
    _KEPT.append(formatted)
    self._orSkip(lambda: formatted.uglySide)
    self.assertFalse(shared.uglySide.isOwned())
    self.assertIs(formatted.serializer(), shared)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Functions Qt calls that a class of Python writes now  # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_q3d_object_copy_values_from(self) -> None:
    """A class of Python writing 'copyValuesFrom' is called by Qt with
    the source, and 'super()' runs Qt's own."""
    from cutienator.occult import Rituals
    from cutienator.QtDataVisualization import Q3DObject
    from cutienator.QtGui import QVector3D
    self.assertNotIn('__virtual_left_out__', Q3DObject.__dict__)
    seen = []  # type: List[Any]

    class Copying(Q3DObject):
      """Notes the source and copies as Qt does."""

      def copyValuesFrom(self, source: Any) -> None:
        """Notes the source, then Qt's own."""
        seen.append(source)
        super().copyValuesFrom(source)

    copying = self._orSkip(Copying)
    source = Q3DObject()
    _KEPT.extend((copying, source))
    source.setPosition(QVector3D(1.0, 2.0, 3.0))
    Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN9Q3DObject14copyValuesFromERKS_',
        _addressOf(copying), _addressOf(source))
    self.assertEqual(len(seen), 1)
    self.assertIs(seen[0], source)
    self.assertEqual(copying.position().z(), 3.0)

  def test_geo_service_provider_factory(self) -> None:
    """A class of Python writing 'createGeocodingManagerEngine' is called
    by Qt with the map, the place of the error and the error text, and
    Qt takes the engine it gives; so are 'createRoutingManagerEngine' and
    'createPlaceManagerEngine', whose engines the program does not hold:
    Python never removes them; 'createMappingManagerEngine' stays
    refused."""
    from cutienator.occult import Rituals, Ugly
    from cutienator.QtCore import QMap, QString, QVariant
    from cutienator.QtLocation import (QGeoCodingManagerEngine,
                                       QGeoRoutingManagerEngine,
                                       QGeoServiceProvider,
                                       QGeoServiceProviderFactory,
                                       QPlaceManagerEngine)
    Factory = QGeoServiceProviderFactory
    table = Factory.__dict__['__virtual_functions__']
    for name in ('createGeocodingManagerEngine',
                 'createRoutingManagerEngine', 'createPlaceManagerEngine'):
      self.assertIn(name, table)
    self.assertEqual([*Factory.__dict__['__virtual_left_out__']],
                     ['createMappingManagerEngine'])
    seen = []  # type: List[Any]

    class Coding(Factory):
      """Gives an engine of its own and says why."""

      def createGeocodingManagerEngine(
          self, parameters: Any, error: Any, errorString: Any) -> Any:
        """Notes the map, writes the error and gives a new engine."""
        seen.append({key: parameters.value(key).toString()
                     for key in parameters.keys()})
        ctypes.c_int.from_address(error).value = (
            QGeoServiceProvider.Error.NotSupportedError.value)
        errorString.append('none here')
        engine = QGeoCodingManagerEngine(QMap[str, QVariant]())
        _KEPT.append(engine)
        return engine

    coding = self._orSkip(Coding)
    _KEPT.append(coding)
    self.assertTrue(coding.uglySide.isOurs())
    parameters = QMap[str, QVariant]()
    parameters.insert('key', QVariant('x'))
    error, text = ctypes.c_int(0), QString()
    address = Rituals.callFrom(
        'QtLocation',
        'ritual_ZNK26QGeoServiceProviderFactory28createGeocodingManagerEngi'
        'neERK4QMapI7QString8QVariantEPN19QGeoServiceProvider5ErrorEPS1_',
        _addressOf(coding), coding._valueOf(parameters),
        ctypes.addressof(error), coding._addressOf(text))
    self.assertEqual(address, _addressOf(_KEPT[-1]))
    self.assertEqual(seen, [{'key': 'x'}])
    self.assertEqual(
        error.value, QGeoServiceProvider.Error.NotSupportedError.value)
    self.assertEqual(str(text), 'none here')
    self.assertTrue(_KEPT[-1].uglySide.isKept())

    class Routing(QGeoRoutingManagerEngine):
      """Routes nowhere."""

      def calculateRoute(self, request: Any) -> Any:
        """No reply."""
        return None

    class Making(Factory):
      """Gives a routing and a place engine it does not hold."""

      def createRoutingManagerEngine(
          self, parameters: Any, error: Any, errorString: Any) -> Any:
        """Notes the map and gives a new engine."""
        seen.append(('routing', parameters.value('key').toString()))
        return Routing(QMap[str, QVariant]())

      def createPlaceManagerEngine(
          self, parameters: Any, error: Any, errorString: Any) -> Any:
        """Notes the map and gives a new engine."""
        seen.append(('place', parameters.value('key').toString()))
        return QPlaceManagerEngine(QMap[str, QVariant]())

    making = Making()
    _KEPT.append(making)
    tail = ('ERK4QMapI7QString8QVariantEPN19QGeoServiceProvider5ErrorEPS1_')
    for word, ritual, engineClass in (
        ('routing',
         'ritual_ZNK26QGeoServiceProviderFactory26createRoutingManagerEng'
         'ine' + tail, QGeoRoutingManagerEngine),
        ('place',
         'ritual_ZNK26QGeoServiceProviderFactory24createPlaceManagerEngin'
         'e' + tail, QPlaceManagerEngine)):
      address = Rituals.callFrom(
          'QtLocation', ritual, _addressOf(making),
          making._valueOf(parameters), None, None)
      self.assertEqual(seen[-1], (word, 'x'))
      gc.collect()
      self.app.processEvents()
      engine = Ugly.at(address).getCuteSide()
      self.assertIsInstance(engine, engineClass)
      self.assertTrue(engine.uglySide.isKept())
      self.assertFalse(engine.uglySide.isGone())

    class Mapping(Factory):
      """Writes the one Qt keeps out of its public API."""

      def createMappingManagerEngine(self, *args: Any) -> None:
        """Gives nothing."""

    with self.assertRaises(NotImplementedError):
      Mapping().uglySide

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Enums and flags Qt takes by reference  # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_chart_view_set_rubber_band(self) -> None:
    """QChartView.setRubberBand takes the flags, one member or a join."""
    self._skipWithoutWidgets()
    from cutienator.QtCharts import QChartView
    Band = QChartView.RubberBand
    view = self._orSkip(QChartView)
    view.setRubberBand(Band.VerticalRubberBand | Band.ClickThroughRubberBand)
    self.assertEqual(view.rubberBand().value, 0x81)
    view.setRubberBand(Band.RectangleRubberBand)
    self.assertEqual(view.rubberBand(), Band.RectangleRubberBand)

  def test_coap_message_set_type(self) -> None:
    """QCoapMessage.setType takes a member of the one-byte enum."""
    from cutienator.QtCoap import QCoapMessage
    message = QCoapMessage()
    self._orSkip(lambda: message.setType(QCoapMessage.Type.Acknowledgment))
    self.assertEqual(message.type(), QCoapMessage.Type.Acknowledgment)
    message.setType(QCoapMessage.Type.Reset)
    self.assertEqual(message.type(), QCoapMessage.Type.Reset)

  def test_surface_shading_changed(self) -> None:
    """The signal 'shadingChanged' is emitted, through the emitting
    function written by hand, with a member, and a function connected to
    it is handed that member."""
    from cutienator.QtGraphs import QSurface3DSeries
    series = self._orSkip(QSurface3DSeries)
    got = []  # type: List[Any]
    series.shadingChanged.connect(got.append)
    series.shadingChanged.emit(QSurface3DSeries.Shading.Smooth)
    series.shadingChanged.emit(QSurface3DSeries.Shading.Flat)
    self.assertEqual(got, [QSurface3DSeries.Shading.Smooth,
                           QSurface3DSeries.Shading.Flat])

  def test_graphs_widget_item_setters(self) -> None:
    """The three setters of Q3DGraphsWidgetItem taking an enum or flags
    by reference, read back by their getters. The item is given its
    widget first: Qt makes the graph the setters write to in
    'setWidget', and reads through nullptr before."""
    from cutienator.QtGraphs import QtGraphs3D
    from cutienator.QtGraphsWidgets import Q3DBarsWidgetItem
    from cutienator.QtQuickWidgets import QQuickWidget
    widget = self._orSkip(QQuickWidget)
    item = self._orSkip(Q3DBarsWidgetItem)
    _KEPT.extend((widget, item))
    self._orSkip(lambda: item.setWidget(widget))
    item.setShadowQuality(QtGraphs3D.ShadowQuality.High)
    self.assertEqual(item.shadowQuality(), QtGraphs3D.ShadowQuality.High)
    item.setGridLineType(QtGraphs3D.GridLineType.Geometry)
    self.assertEqual(item.gridLineType(), QtGraphs3D.GridLineType.Geometry)
    Flag = QtGraphs3D.SelectionFlag
    item.setSelectionMode(Flag.Item | Flag.Row)
    self.assertEqual(item.selectionMode(), Flag.Item | Flag.Row)

  def test_oauth_request_failed(self) -> None:
    """The signal 'requestFailed' is emitted with a member of Error."""
    from cutienator.QtNetworkAuth import (QAbstractOAuth,
                                          QOAuth2AuthorizationCodeFlow)
    flow = self._orSkip(QOAuth2AuthorizationCodeFlow)
    got = []  # type: List[Any]
    flow.requestFailed.connect(got.append)
    flow.requestFailed.emit(QAbstractOAuth.Error.NetworkError)
    self.assertEqual(got, [QAbstractOAuth.Error.NetworkError])

  def test_opc_ua_enums(self) -> None:
    """The setters of QOpcUaAddNodeItem, QOpcUaBrowseRequest and
    QOpcUaStructureDefinition taking an enum or flags by reference, the
    one of 'BrowseDirection' four bytes of 'quint32'."""
    from cutienator.QtOpcUa import (QOpcUa, QOpcUaAddNodeItem,
                                    QOpcUaBrowseRequest,
                                    QOpcUaStructureDefinition)
    item = QOpcUaAddNodeItem()
    self._orSkip(lambda: item.setNodeClass(QOpcUa.NodeClass.Variable))
    self.assertEqual(item.nodeClass(), QOpcUa.NodeClass.Variable)
    request = QOpcUaBrowseRequest()
    Direction = QOpcUaBrowseRequest.BrowseDirection
    request.setBrowseDirection(Direction.Inverse)
    self.assertEqual(request.browseDirection(), Direction.Inverse)
    mask = QOpcUa.NodeClass.Object | QOpcUa.NodeClass.Method
    request.setNodeClassMask(mask)
    self.assertEqual(request.nodeClassMask(), mask)
    definition = QOpcUaStructureDefinition()
    Kind = QOpcUaStructureDefinition.StructureType
    definition.setStructureType(Kind.Union)
    self.assertEqual(definition.structureType(), Kind.Union)

  def test_input_engine_reselect(self) -> None:
    """QVirtualKeyboardInputEngine.reselect takes the flags; with no
    input method Qt answers False."""
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtGui import QGuiApplication
    if not isinstance(QCoreApplication.instance(), QGuiApplication):
      self.skipTest('an input context needs a QGuiApplication, and another '
                    'application was made before these tests')
    from cutienator.QtVirtualKeyboard import (QVirtualKeyboardInputContext,
                                              QVirtualKeyboardInputEngine)
    Flag = QVirtualKeyboardInputEngine.ReselectFlag
    context = self._orSkip(QVirtualKeyboardInputContext)
    _KEPT.append(context)
    engine = context.inputEngine()
    self.assertIsInstance(engine, QVirtualKeyboardInputEngine)
    self.assertIs(engine.reselect(0, Flag.WordAtCursor), False)
    self.assertIs(
        engine.reselect(2, Flag.WordBeforeCursor | Flag.WordAfterCursor),
        False)

  def test_input_method_reselect(self) -> None:
    """QVirtualKeyboardAbstractInputMethod.reselect runs Qt's own on an
    input method Python made; a class writing 'reselect' is handed the
    flags as their member, by the function C++ calls, and, on target
    files built after 2026-12-12, by Qt itself."""
    from cutienator.occult import Rituals
    from cutienator.QtCore import QList
    from cutienator.QtVirtualKeyboard import (
        QVirtualKeyboardAbstractInputMethod, QVirtualKeyboardInputEngine)
    Method = QVirtualKeyboardAbstractInputMethod
    Engine = QVirtualKeyboardInputEngine
    Flag = Engine.ReselectFlag
    self.assertNotIn('__virtual_left_out__', Method.__dict__)

    class Plain(Method):
      """Writes the abstract methods alone."""

      def inputModes(self, locale: str) -> Any:
        """No mode."""
        return QList[Engine.InputMode]()

      def setInputMode(self, locale: str, inputMode: Any) -> bool:
        """Taken."""
        return True

      def setTextCase(self, textCase: Any) -> bool:
        """Taken."""
        return True

      def keyEvent(self, key: Any, text: str, modifiers: Any) -> bool:
        """Not taken."""
        return False

    plain = self._orSkip(Plain)
    _KEPT.append(plain)
    self.assertIs(plain.reselect(3, Flag.WordAtCursor), False)
    seen = []  # type: List[Any]

    class Reselecting(Plain):
      """Notes what Qt hands it."""

      def reselect(self, cursorPosition: int, reselectFlags: Any) -> bool:
        """Notes the place and the flags."""
        seen.append((cursorPosition, reselectFlags))
        return True

    reselecting = Reselecting()
    _KEPT.append(reselecting)
    self.assertTrue(reselecting.uglySide.isOurs())
    both = Flag.WordBeforeCursor | Flag.WordAfterCursor
    taken = self._callTaken(Reselecting, Method, 'reselect',
                            _addressOf(reselecting), 4, both.value)
    self.assertEqual(taken, 1)
    self.assertEqual(seen, [(4, both)])
    self._skipIfBuiltBefore(
        'QtVirtualKeyboard', 'q_virtual_keyboard_abstract_input_method')
    number = ctypes.c_int(Flag.WordAtCursor.value)
    given = Rituals.callFrom(
        'QtVirtualKeyboard',
        'ritual_ZN35QVirtualKeyboardAbstractInputMethod8reselectEiRK6QFlags'
        'IN27QVirtualKeyboardInputEngine12ReselectFlagEE',
        _addressOf(reselecting), 7, ctypes.addressof(number))
    self.assertIs(given, True)
    self.assertEqual(seen[-1], (7, Flag.WordAtCursor))

  def test_nmea_parse_satellite_info(self) -> None:
    """parseSatelliteInfoFromNmea gives the status, the list Qt filled
    and the system Qt wrote, from bytes or a view."""
    from cutienator.QtCore import QByteArrayView, QList
    from cutienator.QtPositioning import (QGeoSatelliteInfo,
                                          QNmeaSatelliteInfoSource)
    Source = QNmeaSatelliteInfoSource
    System = QGeoSatelliteInfo.SatelliteSystem
    source = self._orSkip(lambda: Source(Source.UpdateMode.SimulationMode))
    _KEPT.append(source)
    line = (b'$GPGSV,1,1,04,01,40,083,46,02,17,308,41,12,07,344,39,14,22,'
            b'228,45*7A\r\n')
    infos = QList[QGeoSatelliteInfo]()
    status, filled, system = source.parseSatelliteInfoFromNmea(
        line, infos, System.Undefined)
    self.assertEqual(status, Source.SatelliteInfoParseStatus.FullyParsed)
    self.assertIs(filled, infos)
    self.assertEqual(infos.size(), 4)
    self.assertEqual(system, System.GPS)
    status, filled, system = source.parseSatelliteInfoFromNmea(
        QByteArrayView(), QList[QGeoSatelliteInfo](), System.GLONASS)
    self.assertEqual(status, Source.SatelliteInfoParseStatus.NotParsed)
    self.assertEqual(filled.size(), 0)
    self.assertIsInstance(system, System)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Values Qt moves  # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _ask(self, port: int, path: str) -> bytes:
    """Sends one request to the server at 'port' from a thread, runs the
    events of Qt until the answer is in, and gives the answer."""
    import socket
    got = []  # type: List[bytes]

    def client() -> None:
      """Asks and reads the answer to the end."""
      data = b''
      try:
        with socket.create_connection(('127.0.0.1', port), 5) as line:
          line.sendall(b'GET %s HTTP/1.1\r\nHost: x\r\nConnection: close'
                       b'\r\n\r\n' % path.encode())
          while True:
            chunk = line.recv(4096)
            if not chunk:
              break
            data += chunk
      except OSError as error:
        data += b'<<%s>>' % repr(error).encode()
      got.append(data)

    thread = threading.Thread(target=client)
    thread.start()
    while thread.is_alive():
      self.app.processEvents()
      thread.join(0.01)
    return got[0] if got else b''

  def _server(self) -> Any:
    """Gives a QHttpServer listening on a free port, and the port."""
    from cutienator.QtHttpServer import QHttpServer
    from cutienator.QtNetwork import QHostAddress, QTcpServer
    server = self._orSkip(QHttpServer)
    tcp = QTcpServer()
    local = QHostAddress(QHostAddress.SpecialAddress.LocalHost)
    self.assertTrue(tcp.listen(local, 0))
    self.assertTrue(server.bind(tcp))
    _KEPT.extend((server, tcp))
    return server, tcp.serverPort()

  def test_http_responder_moved(self) -> None:
    """QHttpServerResponder(responder) takes over the answer a handler
    was to give, and answers after the handler returned; the answer is
    done when Python lets go of it."""
    from cutienator.QtCore import QByteArray, QTimer
    from cutienator.QtHttpServer import (QHttpServerRequest,
                                         QHttpServerResponder)
    server, port = self._server()
    kept = []  # type: List[Any]

    refused, emptied = [], []  # type: List[str], List[Any]

    def later(request: QHttpServerRequest,
              responder: QHttpServerResponder) -> None:
      """Keeps the answer for later, and the responder it was taken
      from, which refuses every use from then on."""
      kept.append(QHttpServerResponder(responder))
      emptied.append(responder)
      for use in (
          lambda: responder.write(QByteArray(b'late'), QByteArray(b'x')),
          lambda: responder.isResponseCanceled(),
          lambda: kept[-1].swap(responder),
          lambda: QHttpServerResponder(responder)):
        try:
          use()
        except RuntimeError as error:
          refused.append(str(error))

    self._orSkip(lambda: server.route(
        '/later', QHttpServerRequest.Method.Get, server, later))

    def answer() -> None:
      """Answers by the responder kept, and lets go of it."""
      while kept:
        responder = kept.pop()
        self.assertTrue(responder.uglySide.isOwned())
        responder.write(QByteArray(b'moved'), QByteArray(b'text/plain'),
                        QHttpServerResponder.StatusCode.Ok)

    timer = QTimer()
    timer.timeout.connect(answer)
    timer.start(10)
    try:
      got = self._ask(port, '/later')
    finally:
      timer.stop()
    self.assertIn(b'200', got.split(b'\r\n')[0])
    self.assertTrue(got.endswith(b'moved'))
    self.assertEqual(len(refused), 4, refused)
    for said in refused:
      self.assertIn('moved from', said)
    with self.assertRaises(Exception):
      QHttpServerResponder(None)
    #  Kept beside the one answering, the emptied one is still refused,
    #  and the next request is handed a responder of its own, wherever its
    #  C++ object stands.
    with self.assertRaises(RuntimeError):
      emptied[0].isResponseCanceled()
    for _ in range(3):
      timer.start(10)
      try:
        got = self._ask(port, '/later')
      finally:
        timer.stop()
      self.assertTrue(got.endswith(b'moved'), got)
    self.assertEqual(len(refused), 16)

  def test_http_response_from_file(self) -> None:
    """QHttpServerResponse.fromFile gives a response Python owns, of the
    bytes of the file, or 404 where Qt cannot open it."""
    from cutienator.QtHttpServer import (QHttpServerRequest,
                                         QHttpServerResponder,
                                         QHttpServerResponse)
    Status = QHttpServerResponder.StatusCode
    with tempfile.TemporaryDirectory() as folder:
      path = os.path.join(folder, 'page.txt')
      with open(path, 'wb') as file:
        file.write(b'from a file')
      response = self._orSkip(lambda: QHttpServerResponse.fromFile(path))
      self.assertTrue(response.uglySide.isOwned())
      self.assertEqual(response.statusCode(), Status.Ok)
      self.assertEqual(bytes(response.data()), b'from a file')
      missing = QHttpServerResponse.fromFile(os.path.join(folder, 'x.txt'))
      self.assertEqual(missing.statusCode(), Status.NotFound)
      server, port = self._server()

      def page(request: QHttpServerRequest,
               responder: QHttpServerResponder) -> None:
        """Answers with the file."""
        responder.sendResponse(QHttpServerResponse.fromFile(path))

      server.route('/page', QHttpServerRequest.Method.Get, server, page)
      self.assertTrue(self._ask(port, '/page').endswith(b'from a file'))

  def test_audio_buffer_const_data(self) -> None:
    """QAudioBuffer.constData gives a copy of the bytes of the sound."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtMultimedia import QAudioBuffer, QAudioFormat
    sound = QAudioFormat()
    sound.setSampleRate(8000)
    sound.setChannelCount(1)
    sound.setSampleFormat(QAudioFormat.SampleFormat.UInt8)
    buffer = self._orSkip(
        lambda: QAudioBuffer(QByteArray(b'\x01\x02\x03\x04'), sound))
    given = buffer.constData()
    self.assertIsInstance(given, bytes)
    self.assertEqual(given, b'\x01\x02\x03\x04')
    self.assertEqual(QAudioBuffer().constData(), b'')

  def test_ocsp_responder(self) -> None:
    """QOcspResponse.responder gives a QSslCertificate Python owns."""
    from cutienator.QtNetwork import QOcspResponse, QSslCertificate
    response = QOcspResponse()
    certificate = self._orSkip(response.responder)
    self.assertIsInstance(certificate, QSslCertificate)
    self.assertTrue(certificate.isNull())
    self.assertTrue(certificate.uglySide.isOwned())

  def test_js_managed_value(self) -> None:
    """'prototype', 'jsMetaType' and 'jsMetaInstantiate' each give a new
    QJSManagedValue."""
    from cutienator.QtQml import QJSEngine, QJSManagedValue, QJSValue
    engine = self._orSkip(QJSEngine)
    _KEPT.append(engine)
    value = QJSManagedValue(engine.evaluate('({x: 1, y: "s"})'), engine)
    prototype = value.prototype()
    self.assertIsInstance(prototype, QJSManagedValue)
    self.assertTrue(prototype.isObject())
    shape = value.jsMetaType()
    self.assertTrue(shape.isJsMetaType())
    self.assertEqual([*shape.jsMetaMembers()], ['x', 'y'])
    made = shape.jsMetaInstantiate([QJSValue(5), QJSValue('w')])
    self.assertTrue(made.isObject())
    self.assertEqual(made.property('x').toInt(), 5)
    self.assertEqual(made.property('y').toString(), 'w')
    self.assertTrue(shape.jsMetaInstantiate().isObject())

  def test_event_filter_lists_in_place(self) -> None:
    """'selectClausesRef' and 'whereClauseRef' give the lists the
    EventFilter holds: a change through them changes the filter."""
    from cutienator.QtOpcUa import (QOpcUaContentFilterElement,
                                    QOpcUaMonitoringParameters,
                                    QOpcUaSimpleAttributeOperand)
    eventFilter = QOpcUaMonitoringParameters.EventFilter()
    select = self._orSkip(eventFilter.selectClausesRef)
    select.append(QOpcUaSimpleAttributeOperand())
    self.assertEqual(eventFilter.selectClauses().size(), 1)
    where = eventFilter.whereClauseRef()
    where.append(QOpcUaContentFilterElement())
    self.assertEqual(eventFilter.whereClause().size(), 1)

  def test_canvas_custom_brush_as_brush(self) -> None:
    """Qt's 'operator QCanvasBrush()' of QCanvasCustomBrush is
    QCanvasBrush(brush), and the docstring says so."""
    from cutienator.QtCanvasPainter import QCanvasBrush, QCanvasCustomBrush
    self.assertIn("'QCanvasBrush(brush)'", QCanvasCustomBrush.__doc__)
    brush = self._orSkip(lambda: QCanvasBrush(QCanvasCustomBrush()))
    self.assertIsInstance(brush, QCanvasBrush)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What stays, and says why  # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_stubs_say_their_road(self) -> None:
    """Each stub that stays raises NotImplementedError naming it, and its
    docstring names the road."""
    from cutienator import Qt3DRender
    from cutienator.QtCore5Compat import QStringRef
    from cutienator.QtGrpcQuick import QQmlAbstractGrpcChannel
    from cutienator.QtProtobuf import QProtobufRepeatedIterator
    from cutienator.QtQml import QJSListForInIterator, QJSListForOfIterator
    from cutienator.QtSerialBus import QCanDbcFileParser
    from cutienator import QtTaskTree
    from cutienator.QtWebEngineCore import QWebEngineNewWindowRequest
    from cutienator.QtXml import QDomNodeList
    for name in ('rbegin', 'rend', 'crbegin', 'crend'):
      self._assertRoad(QStringRef, name, 'QStringRef')
      self._assertRoad(QDomNodeList, name, 'QDomNodeList')
    #  QAbstractTextureImage and QTextureImageDataGenerator are made since
    #  2026-12-20 (the ledger's P47); see
    #  'tests/test_ledger_texture_image_generator.py'.
    for told in (Qt3DRender.QAbstractTextureImage.dataGenerator.__doc__,
                 Qt3DRender.QTextureImageDataGenerator.__call__.__doc__):
      self.assertIn('abstract method', ' '.join(told.split()))
    #  QQmlAbstractGrpcChannel is made since 2026-12-14 (the ledger's
    #  P48); see 'tests/test_ledger_p48_grpc_channel.py'.
    self.assertIn('abstract method', QQmlAbstractGrpcChannel.channel.__doc__)
    self._assertRoad(QProtobufRepeatedIterator, 'fromList',
                     'QProtobufRepeatedIterator')
    self._assertRoad(QJSListForInIterator, 'init', 'QJSListForInIterator')
    self._assertRoad(QJSListForOfIterator, 'hasNext', 'QJSListForOfIterator')
    self._assertRoad(QJSListForOfIterator, 'next', 'QJSListForOfIterator')
    #  'onStorageDone' and 'onStorageSetup' of QTaskTree are written
    #  since 2026-12-14 (the ledger's row 6); see
    #  'tests/test_ledger_row6_task_tree_storage.py'.
    for name in ('onStorageDone', 'onStorageSetup'):
      self.assertNotIsInstance(
          QtTaskTree.QTaskTree.__dict__[name], staticmethod)
    self._assertRoad(QtTaskTree.When, 'kickerForSignal', 'QtTaskTree.When')
    self._assertRoad(QCanDbcFileParser, 'messageValueDescriptions',
                     'QCanDbcFileParser')
    self._assertRoad(QWebEngineNewWindowRequest, '__init__',
                     'QWebEngineNewWindowRequest')

  def test_left_out_say_why(self) -> None:
    """Each function Qt calls that stays left out is named in the class
    docstring with the reason; a class of Python writing one is refused
    as it is made, where the class can be made."""
    from cutienator import Qt3DRender
    from cutienator.QtCore5Compat import QXmlDefaultHandler
    from cutienator.QtGrpcQuick import QQmlAbstractGrpcChannel
    from cutienator.QtLocation import QGeoServiceProviderFactory
    from cutienator.QtPositioning import QNmeaSatelliteInfoSource
    from cutienator.QtQuick3D import QQuick3DObject
    from cutienator.QtWebView import QWebViewSettings
    for owner, names in (
        (QWebViewSettings, ('doSetAttribute', 'doTestAttribute')),
        (QGeoServiceProviderFactory, ('createMappingManagerEngine',)),
        (QXmlDefaultHandler, ('resolveEntity',))):
      self.assertEqual(
          sorted(owner.__dict__['__virtual_left_out__']), sorted(names))
    self.assertIn('road', QWebViewSettings.__doc__.lower())
    #  The two of QNmeaSatelliteInfoSource are left out no longer (the
    #  ledger's P45, 2026-12-14): a class of Python writing one is made.
    self.assertNotIn(
        '__virtual_left_out__', QNmeaSatelliteInfoSource.__dict__)
    #  Nor is 'channel' of QQmlAbstractGrpcChannel (P48, the same day),
    #  nor 'dataGenerator' of QAbstractTextureImage (P47, 2026-12-20).
    self.assertNotIn(
        '__virtual_left_out__', QQmlAbstractGrpcChannel.__dict__)
    self.assertNotIn(
        '__virtual_left_out__', Qt3DRender.QAbstractTextureImage.__dict__)
    #  Nor is 'updateSpatialNode' of QQuick3DObject (P197, 2026-12-22): a
    #  class of Python writing it is made.
    self.assertNotIn('__virtual_left_out__', QQuick3DObject.__dict__)

    class Spatial(QQuick3DObject):
      """Writes the one taking a QSSGRenderGraphObject."""

      def updateSpatialNode(self, node: Any) -> Any:
        """Gives the node."""
        return node

    self.assertIsInstance(
        self._orSkip(lambda: Spatial()), QQuick3DObject)

    class Parsing(QNmeaSatelliteInfoSource):
      """Writes one taking a list to fill by reference."""

      def parseSatellitesInUseFromNmea(self, *args: Any) -> Any:
        """Gives nothing."""

    made = self._orSkip(lambda: Parsing(
        QNmeaSatelliteInfoSource.UpdateMode.SimulationMode))
    _KEPT.append(made)
    self.assertIsInstance(made, QNmeaSatelliteInfoSource)
