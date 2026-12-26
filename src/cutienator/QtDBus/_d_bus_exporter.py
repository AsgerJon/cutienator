"""DBusExporter serves objects of a program to other programs on D-Bus."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import re
import typing
from typing import TYPE_CHECKING
from xml.sax.saxutils import quoteattr

from ..cute import Property, Signal, Slot
from ..occult import Rituals
from ..QtCore import QList, QVariant
from . import QDBusConnection, QDBusMessage, QDBusVirtualObject
from ._d_bus_call import DBusCall
from ._d_bus_fault import DBusFault
from ._d_bus_translators import DBusTranslators
from ._d_bus_typed import DBusTyped
from ._d_bus_types import DBusTypes

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple

#  The interface of D-Bus every object offers its properties by.
PROPERTIES = 'org.freedesktop.DBus.Properties'
#  The option of 'registerObject' putting the named children of an
#  object on the bus too, 'ExportChildObjects'.
CHILDREN = 0x1000
#  The option putting the adaptors of an object on the bus,
#  'ExportAdaptors'; and what an adaptor offers, all its contents, as Qt
#  exports an adaptor, 'ExportAllContents'.
ADAPTORS = 0x01
CONTENTS = 0xff0
#  The interfaces Qt answers for every object itself, after asking the
#  exporter: its description, through 'introspect', and 'Ping'.
LEFT_TO_QT = ('org.freedesktop.DBus.Introspectable',
              'org.freedesktop.DBus.Peer')
#  The errors of D-Bus an exporter answers with.
UNKNOWN_METHOD = 'org.freedesktop.DBus.Error.UnknownMethod'
UNKNOWN_OBJECT = 'org.freedesktop.DBus.Error.UnknownObject'
UNKNOWN_INTERFACE = 'org.freedesktop.DBus.Error.UnknownInterface'
UNKNOWN_PROPERTY = 'org.freedesktop.DBus.Error.UnknownProperty'
INVALID_ARGS = 'org.freedesktop.DBus.Error.InvalidArgs'
READ_ONLY = 'org.freedesktop.DBus.Error.PropertyReadOnly'
FAILED = 'org.freedesktop.DBus.Error.Failed'


class DBusExporter(QDBusVirtualObject):
  """
  Serves the objects of a program put at one path of D-Bus by
  'QDBusConnection.registerObject': it takes each message for the path,
  calls the method or reads or sets the property it names, and answers;
  and sends each signal of the objects out. Qt serves an object of one
  of its own classes itself; an object of a class of a program is
  served here, since what Qt serves is what moc wrote of a class, and
  a class of Python has its type hints instead:

    @ClassInfo({'D-Bus Interface': 'org.example.Player'})
    class Player(QObject):
      changed = Signal(str)

      @Slot
      def Seek(self, offset: int) -> None: ...

      @Property(str)
      def PlaybackStatus(self) -> str: ...

    bus.registerObject('/org/example/Player', Player(),
                       QDBusConnection.RegisterOption.ExportAllContents)

  This file is written by hand.

  What is offered
  ---------------

  - The interface named by the class info 'D-Bus Interface', or by
    the interface 'registerObject' is given; else the name Qt makes of
    the application, its organization's domain and the class; see
    'interfaceOf'.
  - As the options of 'registerObject' say, as in Qt: its slots ('@Slot')
    as methods, its signals of a program as signals, its properties
    ('Property') as properties, each typed by its hints; see
    'DBusTypes'. A method giving several values hints a 'Tuple'.
  - Several objects at one path, each with its own interface, as MPRIS
    asks: one path, 'org.mpris.MediaPlayer2' and
    'org.mpris.MediaPlayer2.Player'.
  - With 'ExportAdaptors', the default of 'registerObject', as in Qt:
    each adaptor of the object, a child of a class of the program built
    on QDBusAbstractAdaptor, under the interface its class info 'D-Bus
    Interface' names, with all its slots, signals and properties. The
    object itself may then be a plain QObject.
  - With 'ExportChildObjects', as in Qt, each child of the object with
    an 'objectName', and each of its children so on, at the path and
    the names: '/app/kid/grandkid', offering what the same options say
    of it. A child of a class of Qt is left out: its types are not
    hinted. A path holds children only when the first object put there
    asks for them; Qt then gives the exporter every path below it.
  - 'org.freedesktop.DBus.Properties': 'Get', 'Set', 'GetAll', and
    'PropertiesChanged' sent each time a property is set.
  - 'org.freedesktop.DBus.Introspectable', through 'introspect'.
  - Where no D-Bus runs, as on Windows and macOS, the same objects are
    served the same way over the carrier, to other programs of
    cutienator; see 'DBusCarrier'. 'serveCall' is what both use.

  What to expect
  --------------

  - A call with arguments not of the types the method names is answered
    with 'InvalidArgs'; one of an unknown method with 'UnknownMethod'.
  - A method that raises, or gives a value not of its return hint: the
    caller is answered with 'Failed', naming what was raised, and it is
    raised where Python was, as any error of the program.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  The exporter of each path, by the name of the bus and the path, kept
  #  alive here for as long as the path is registered.
  __path_exporters__ = {}  # type: Dict[Tuple[str, str], DBusExporter]

  #  Private Variables
  #  The bus and the path, and what each interface offers, by its name:
  #  the object, its methods, signals and properties, what was connected
  #  to send its signals out, and the options it was put there with;
  #  whether Qt gives every path below; and the offers of each child,
  #  by its path, made when it is first reached.
  __exporter_bus__ = None
  __exporter_path__ = None
  __exporter_offers__ = None
  __exporter_subpath__ = False
  __child_offers__ = None
  #  The carrier it serves through, where no D-Bus runs; else None.
  __exporter_carrier__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def isOfProgram(target: Any) -> bool:
    """Says whether an object is of a class of a program, which Qt
    cannot serve: one no cute class of Qt is."""
    return target is not None and '__qt_class__' not in vars(type(target))

  @staticmethod
  def interfaceOf(target: Any) -> str:
    """
    Gives the interface an object offers: its class info 'D-Bus
    Interface', else the name Qt makes, as 'qDBusInterfaceFromMetaObject'
    of qdbusmisc.cpp makes it, which Qt's library does not offer: the
    name of the application and its organization's domain, the other
    way round, then the name of the class. With the application named
    'notes' and the domain 'example.com', 'com.example.notes.Notes';
    with no domain, 'local.notes.Notes'; with no name of the
    application, or one the domain names of D-Bus cannot hold, as one
    with a space, 'local.Notes'.
    """
    from ..QtCore import QCoreApplication
    info = type(target).getClassInfo()
    if 'D-Bus Interface' in info:
      return info['D-Bus Interface']
    name = type(target).__name__
    if name.startswith('QDBus'):
      return 'org.qtproject.QtDBus.%s' % name
    if len(name) >= 2 and name[0] == 'Q' and name[1].isupper():
      return 'org.qtproject.Qt.%s' % name
    application = QCoreApplication.instance()
    appName = application.applicationName() if application else ''
    if not appName:
      return 'local.%s' % name
    domain = application.organizationDomain()
    domainName = '%s.%s' % (appName, domain or 'local')
    try:
      encoded = domainName.encode('idna').decode('ascii')
    except UnicodeError:
      return 'local.%s' % name
    #  Hyphens are not allowed in the names of interfaces: underscores.
    encoded = encoded.replace('-', '_')
    if not re.fullmatch(r'[A-Za-z0-9_.]+', encoded):
      return 'local.%s' % name
    #  The other way round; a part beginning with a digit gets an
    #  underscore before it, as no part of a name of D-Bus begins so.
    parts = [part for part in encoded.split('.') if part]
    composed = ''.join('%s%s.' % ('_' if part[0].isdigit() else '', part)
                       for part in reversed(parts))
    return '%s%s' % (composed, name)

  @classmethod
  def adaptorsOf(cls, target: Any) -> List[Any]:
    """Gives the adaptors of an object that are of a class of a program:
    its children built on QDBusAbstractAdaptor."""
    from ..QtCore import QObject
    from . import QDBusAbstractAdaptor
    if target is None:
      return []
    return [child for child in QObject.children(target)
            if isinstance(child, QDBusAbstractAdaptor)
            and cls.isOfProgram(child)]

  @classmethod
  def servesTarget(cls, target: Any, options: int) -> bool:
    """Says whether an exporter serves an object put on the bus with the
    options, rather than Qt: an object of a class of a program, or one
    with adaptors of a class of a program, put there with them."""
    if cls.isOfProgram(target):
      return True
    return bool(options & ADAPTORS) and bool(cls.adaptorsOf(target))

  @classmethod
  def _offersOf(cls, target: Any, interface: Optional[str],
                options: int) -> List[Tuple[str, Dict[str, Any]]]:
    """Gives what an object put on the bus with the options offers, each
    interface with its offer: the object itself, when it is of a class
    of a program, and its adaptors, with 'ExportAdaptors'."""
    offers = []  # type: List[Tuple[str, Dict[str, Any]]]
    if cls.isOfProgram(target) and (interface or options & CONTENTS):
      offers.append((interface or cls.interfaceOf(target),
                     cls._findOffer(target, options)))
    if options & ADAPTORS:
      for adaptor in cls.adaptorsOf(target):
        offer = cls._findOffer(adaptor, CONTENTS)
        offer['adaptor'] = True
        offers.append((cls.interfaceOf(adaptor), offer))
    return offers

  @staticmethod
  def _findOffer(target: Any, options: int) -> Dict[str, Any]:
    """
    Gives what an object offers, as the options of 'registerObject'
    say: its methods by name, each its form, its return hint and its
    signature in and out; its signals by name, each its types; its
    properties by name.

    Raises
    ------

    TypeError
      A hint has no type of D-Bus.
    """
    slotsWanted = options & 0x110
    signalsWanted = options & 0x220
    propertiesWanted = options & 0x440
    methods, signals, properties = {}, {}, {}
    objectClass = type(target)
    if slotsWanted:
      for name, entries in Slot.findSlots(objectClass).items():
        form, giving = entries[0]
        outputs = DBusTypes.outputsOf(giving)
        methods[name] = (form, giving, outputs,
                         [DBusTypes.signatureOf(each) for each in form],
                         [DBusTypes.signatureOf(each) for each in outputs])
    if signalsWanted:
      for name, signal in Signal._findDeclared(objectClass).items():
        form = signal.getForms()[0]
        signals[name] = (form, [DBusTypes.signatureOf(each)
                                for each in form])
    if propertiesWanted:
      for name, held in Property.findProperties(objectClass).items():
        kind = held.getPropertyType(objectClass)
        properties[name] = (held, kind, DBusTypes.signatureOf(kind))
    return dict(target=target, methods=methods, signals=signals,
                properties=properties, links=[], options=options)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CLASS METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def registerTarget(cls, bus: QDBusConnection, path: str,
                     interface: Optional[str], target: Any,
                     options: int) -> bool:
    """
    Puts an object of a program on the bus at a path, under its
    interface, or the one given; see the class. Gives False, as Qt does,
    when the path holds that interface already, or the bus refuses the
    path.

    Raises
    ------

    TypeError
      A hint of what the object offers has no type of D-Bus.
    """
    from . import QDBusConnection as Connection
    from ._d_bus_carrier import DBusCarrier
    key = (bus.name(), path)
    exporter = cls.__path_exporters__.get(key, None)
    offers = cls._offersOf(target, interface, options)
    children = bool(options & CHILDREN)
    if exporter is None:
      exporter = cls()
      exporter.__exporter_bus__ = bus
      exporter.__exporter_path__ = path
      exporter.__exporter_offers__ = {}
      exporter.__exporter_subpath__ = children
      exporter.__child_offers__ = {}
      if bus.isConnected():
        subPath = Connection.VirtualObjectRegisterOption.SubPath
        singleNode = Connection.VirtualObjectRegisterOption.SingleNode
        if not bus.registerVirtualObject(
            path, exporter, subPath if children else singleNode):
          return False
      else:
        carrier = DBusCarrier.of(bus)
        exporter.__exporter_carrier__ = carrier
        carrier.addExporter(path, exporter)
      cls.__path_exporters__[key] = exporter
    elif any(name in exporter.__exporter_offers__ for name, _ in offers):
      return False
    elif children and not exporter.__exporter_subpath__:
      return False
    for name, offer in offers:
      exporter.__exporter_offers__[name] = offer
      exporter._linkOffer(path, name, offer)
      if exporter.__exporter_carrier__ is not None:
        #  Where no D-Bus runs, a media player is shown by the system.
        DBusTranslators.publish(path, name, offer)
    if children:
      exporter._reachChildren(path, target, options)
    return True

  @classmethod
  def unregisterPath(cls, bus: QDBusConnection, path: str) -> bool:
    """Takes the objects at a path off the bus; False when no exporter
    serves the path."""
    exporter = cls.__path_exporters__.pop((bus.name(), path), None)
    if exporter is None:
      return False
    every = [*exporter.__exporter_offers__.values()]
    for offers in exporter.__child_offers__.values():
      every.extend(offers.values())
    for offer in every:
      for unlink in offer['links']:
        unlink()
    carrier = exporter.__exporter_carrier__
    if carrier is not None:
      carrier.removeExporter(path)
      DBusTranslators.unpublish(path)
    return True

  @classmethod
  def targetAt(cls, bus: QDBusConnection, path: str) -> Optional[Any]:
    """Gives the object of a program that lies at a path of a bus, the
    exporter lying there for it; None where no exporter serves the path.
    'QDBusConnection.objectRegisteredAt' asks this first. Of an adaptor it
    is the object the adaptor is for, as that was put there. Written by hand
    on 2026-12-26 (the ledger's P348)."""
    from . import QDBusAbstractAdaptor
    name = bus.name()
    for (held, _), exporter in [*cls.__path_exporters__.items()]:
      if held != name:
        continue
      for offer in (exporter._offersAt(path) or {}).values():
        target = offer['target']
        if isinstance(target, QDBusAbstractAdaptor):
          return target.parent()
        return target
    return None

  def hasSubPaths(self) -> bool:
    """Says whether the exporter serves the paths below its own, for the
    children of its objects."""
    return self.__exporter_subpath__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def introspect(self, path: str) -> str:
    """Gives the interfaces at the path as D-Bus describes them, for
    'org.freedesktop.DBus.Introspectable', and the named children
    there, when the object was put there with its children."""
    offers = self._offersAt(path) or {}
    lines = []  # type: List[str]
    for name, offer in offers.items():
      lines.append('  <interface name=%s>' % quoteattr(name))
      for method, (form, _, _, ins, outs) in offer['methods'].items():
        lines.append('    <method name=%s>' % quoteattr(method))
        lines.extend('      <arg type=%s direction="in"/>' % (
            quoteattr(each),) for each in ins)
        lines.extend('      <arg type=%s direction="out"/>' % (
            quoteattr(each),) for each in outs)
        lines.append('    </method>')
      for signal, (_, ins) in offer['signals'].items():
        lines.append('    <signal name=%s>' % quoteattr(signal))
        lines.extend('      <arg type=%s/>' % (quoteattr(each),)
                     for each in ins)
        lines.append('    </signal>')
      for held, (prop, _, signature) in offer['properties'].items():
        access = 'readwrite' if prop.isWritable() else 'read'
        lines.append('    <property name=%s type=%s access="%s"/>' % (
            quoteattr(held), quoteattr(signature), access))
      lines.append('  </interface>')
    for childName in self._childNamesAt(offers):
      lines.append('  <node name=%s/>' % quoteattr(childName))
    return '\n'.join(lines) + '\n'

  def handleMessage(self, message: QDBusMessage,
                    connection: QDBusConnection) -> bool:
    """Answers a message for the path over D-Bus: a call of a method of
    one of the interfaces, or of 'org.freedesktop.DBus.Properties'; see
    'serveCall'. Gives True, the message taken; False for what Qt
    answers itself, after asking here: 'Introspect', from what
    'introspect' gives, and 'Ping'."""
    if message.type() != QDBusMessage.MessageType.MethodCallMessage:
      return False
    interface, member = message.interface(), message.member()
    if interface in LEFT_TO_QT:
      return False
    given = message.arguments()
    #  Qt lends the message and the connection for this call only: the
    #  call keeps copies, for a slot answering later, made now, as a cute
    #  object makes its C++ object at its first use.
    keptConnection = QDBusConnection(connection)
    keptMessage = QDBusMessage(message)
    keptConnection.uglySide, keptMessage.uglySide
    call = DBusCall(keptConnection, keptMessage)
    try:
      values, hints = self.serveCall(
          message.path(), interface, member,
          [given[index] for index in range(len(given))], call)
    except DBusFault as fault:
      if not call.isDelayedReply():
        self._answerError(message, connection, fault.getName(),
                          fault.getText())
      fault.keepProgramError()
      return True
    if call.isDelayedReply():
      return True
    try:
      self._answerValues(message, connection, values, hints)
    except Exception as exception:
      text = '%s: %s' % (type(exception).__name__, exception)
      self._answerError(message, connection, FAILED, text)
      Rituals.keepException(exception)
    return True

  def serveCall(self, path: str, interface: str, member: str,
                given: List[Any], call: Optional[DBusCall] = None,
                ) -> Tuple[List[Any], List[Any]]:
    """
    Serves a call, from D-Bus or the carrier: the method or property of
    the object at the path it names, with its arguments, each a value of
    Python or a QVariant; gives the values to answer with and the hint
    of each. While the method runs, 'call' is the call the object, and
    the parent of an adaptor, serve, as 'QDBusContext' tells it; when
    the method answers later ('setDelayedReply'), nothing is given back
    to answer with.

    Raises
    ------

    DBusFault
      No object is at the path ('UnknownObject'), no method of the name
      ('UnknownMethod'), arguments not of the types the method takes
      ('InvalidArgs'), or the method raised or gave a value not of its
      return hint ('Failed'), which the transport raises where Python is
      once the caller has its answer; see 'DBusFault.keepProgramError'.
    """
    from ..QtCore import QObject
    offers = self._offersAt(path)
    if offers is None:
      raise DBusFault(UNKNOWN_OBJECT, 'No object at %r.' % (path,))
    if interface == PROPERTIES:
      return self._serveProperties(member, given, offers)
    found = self._findMethod(offers, interface, member)
    if found is None:
      infoSpec = """No method '%s' in interface '%s' at '%s'."""
      raise DBusFault(UNKNOWN_METHOD, infoSpec % (member, interface, path))
    offer, method = found
    form, giving, outputs, _, _ = method
    try:
      arguments = self._readArguments(given, [*form])
    except TypeError as typeError:
      raise DBusFault(INVALID_ARGS, str(typeError))
    if call is not None:
      call.setReplyHints([*outputs])
    target = offer['target']
    targets = [target]
    if offer.get('adaptor', False) and QObject.parent(target) is not None:
      targets.append(QObject.parent(target))
    try:
      with DBusCall.serving(targets, call):
        answer = getattr(target, member)(*arguments)
      if call is not None and call.isDelayedReply():
        return [], []
      values = [] if not outputs else (
          [*answer] if len(outputs) > 1 else [answer])
      if len(values) != len(outputs):
        infoSpec = """The slot '%s' gave %r, and its return hint names %d
        values."""
        info = infoSpec % (member, answer, len(outputs))
        raise TypeError(' '.join(info.split()))
      for value, hint in zip(values, outputs):
        if not DBusTypes.fits(value, hint):
          infoSpec = """%r is not of the type '%s' names, D-Bus '%s'."""
          info = infoSpec % (value, getattr(hint, '__name__', hint),
                             DBusTypes.signatureOf(hint))
          raise TypeError(' '.join(info.split()))
    except Exception as exception:
      raise DBusFault(FAILED, '%s: %s' % (type(exception).__name__,
                                          exception), exception)
    return values, [*outputs]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PRIVATE METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _offersAt(self, path: str) -> Optional[Dict[str, Any]]:
    """Gives what is offered at a path: the objects put at the path of
    the exporter, or a named child of one put there with its children,
    found by the names below the path; None when nothing is there."""
    own = self.__exporter_path__
    if path == own:
      return self.__exporter_offers__
    prefix = own if own.endswith('/') else own + '/'
    if not path.startswith(prefix):
      return None
    known = self.__child_offers__.get(path, None)
    if known is not None:
      return known
    names = [part for part in path[len(prefix):].split('/') if part]
    for offer in self.__exporter_offers__.values():
      if not offer['options'] & CHILDREN:
        continue
      found = offer['target']
      for childName in names:
        found = self._findChild(found, childName)
        if found is None:
          break
      if found is not None:
        return self._offerChild(path, found, offer['options'])
    return None

  @staticmethod
  def _findChild(parent: Any, name: str) -> Optional[Any]:
    """Gives the child of an object of the 'objectName', when it is of
    a class of a program, which the exporter can serve."""
    from ..QtCore import QObject
    for child in QObject.children(parent):
      if QObject.objectName(child) == name and DBusExporter._isServedChild(
          child):
        return child
    return None

  @classmethod
  def _isServedChild(cls, child: Any) -> bool:
    """Says whether a child is served at a path of its own: one of a
    class of a program, or with adaptors of one; an adaptor is not, as
    it is offered at the path of its object."""
    from . import QDBusAbstractAdaptor
    if isinstance(child, QDBusAbstractAdaptor):
      return False
    return cls.servesTarget(child, ADAPTORS)

  def _childNamesAt(self, offers: Dict[str, Any]) -> List[str]:
    """Gives the names of the children of the objects of the offers that
    are on the bus, each once, in order."""
    from ..QtCore import QObject
    names = []  # type: List[str]
    for offer in offers.values():
      if not offer['options'] & CHILDREN:
        continue
      for child in QObject.children(offer['target']):
        name = QObject.objectName(child)
        if name and self._isServedChild(child) and name not in names:
          names.append(name)
    return names

  def _offerChild(self, path: str, child: Any,
                  options: int) -> Dict[str, Any]:
    """Gives what a child offers at its path, made once and kept, with
    its signals sent out from then on."""
    offers = dict(self._offersOf(child, None, options))
    self.__child_offers__[path] = offers
    for name, offer in offers.items():
      self._linkOffer(path, name, offer)
    return offers

  def _reachChildren(self, path: str, target: Any, options: int) -> None:
    """Makes the offers of the named children of an object, and theirs,
    so their signals go out from the start."""
    from ..QtCore import QObject
    prefix = path if path.endswith('/') else path + '/'
    for child in QObject.children(target):
      name = QObject.objectName(child)
      if not name or not self._isServedChild(child):
        continue
      childPath = prefix + name
      if childPath not in self.__child_offers__:
        self._offerChild(childPath, child, options)
      self._reachChildren(childPath, child, options)

  def _findMethod(self, offers: Dict[str, Any], interface: str,
                  member: str) -> Optional[tuple]:
    """Gives the offer and method a call names: in its interface, or in
    any, for a call naming none, as D-Bus allows."""
    if interface:
      offer = offers.get(interface, None)
      if offer is None or member not in offer['methods']:
        return None
      return offer, offer['methods'][member]
    for offer in offers.values():
      if member in offer['methods']:
        return offer, offer['methods'][member]
    return None

  def _answerError(self, message: QDBusMessage,
                   connection: QDBusConnection, name: str,
                   text: str) -> None:
    """Answers a call with an error of D-Bus, when an answer is
    wanted."""
    if message.isReplyRequired():
      connection.send(message.createErrorReply(name, text))

  def _answerValues(self, message: QDBusMessage,
                    connection: QDBusConnection, values: List[Any],
                    hints: List[Any]) -> None:
    """Answers a call with values, each written as its hint names."""
    if not message.isReplyRequired():
      return
    written = [DBusTypes.marshal(value, hint)
               for value, hint in zip(values, hints)]
    connection.send(message.createReply(QList[QVariant](written)))

  @staticmethod
  def _readArguments(given: List[Any], hints: List[Any]) -> List[Any]:
    """
    Gives the arguments of a call, each as its hint names.

    Raises
    ------

    TypeError
      The call carries another number of arguments, or one not of the
      type its hint names.
    """
    if len(given) != len(hints):
      infoSpec = """The method takes %d arguments, and the call carries
      %d."""
      info = infoSpec % (len(hints), len(given))
      raise TypeError(' '.join(info.split()))
    return [DBusTypes.readValue(given[index], hint)
            for index, hint in enumerate(hints)]

  def _serveProperties(self, member: str, given: List[Any],
                       offers: Dict[str, Any]) -> Tuple[List[Any],
                                                        List[Any]]:
    """
    Serves a call of 'org.freedesktop.DBus.Properties': 'Get', 'Set' or
    'GetAll', each value given inside a variant as exactly the type of
    its property; see 'DBusTyped'.

    Raises
    ------

    DBusFault
      No such interface, property or method, a property read only, or a
      value not of the type of the property.
    """
    arguments = [DBusTypes.readValue(each, typing.Any) for each in given]
    if member == 'GetAll' and len(arguments) == 1:
      offer = offers.get(arguments[0], None)
      if offer is None:
        raise DBusFault(UNKNOWN_INTERFACE,
                        'No interface %r here.' % (arguments[0],))
      values = {name: self._typedOf(offer, name)
                for name in offer['properties']}
      return [values], [typing.Dict[str, typing.Any]]
    if member not in ('Get', 'Set') or len(arguments) != (
        2 if member == 'Get' else 3):
      raise DBusFault(UNKNOWN_METHOD,
                      'No method %r of %s.' % (member, PROPERTIES))
    offer = offers.get(arguments[0], None)
    if offer is None or arguments[1] not in offer['properties']:
      raise DBusFault(UNKNOWN_PROPERTY, 'No property %r of %r here.' % (
          arguments[1], arguments[0]))
    name = arguments[1]
    if member == 'Get':
      return [self._typedOf(offer, name)], [typing.Any]
    prop, kind, _ = offer['properties'][name]
    if not prop.isWritable():
      raise DBusFault(READ_ONLY, 'The property %r is read only.' % (name,))
    try:
      value = DBusTypes.readValue(given[2], kind)
    except TypeError as typeError:
      raise DBusFault(INVALID_ARGS, str(typeError))
    setattr(offer['target'], name, value)
    return [], []

  @staticmethod
  def _typedOf(offer: Dict[str, Any], name: str) -> DBusTyped:
    """Gives the value of a property of an object, to go inside a
    variant as exactly the type of the property."""
    _, kind, _ = offer['properties'][name]
    return DBusTyped(getattr(offer['target'], name), kind)

  def _linkOffer(self, path: str, name: str,
                 offer: Dict[str, Any]) -> None:
    """Sends each signal of the object out, and 'PropertiesChanged' each
    time a property is set, from its path, under the interface."""
    target = offer['target']
    for signal, (form, _) in offer['signals'].items():
      def send(*values: Any, signal: str = signal,
               form: tuple = form) -> None:
        self._sendSignal(path, name, signal, [*values], [*form])

      connection = getattr(target, signal).connect(send)
      offer['links'].append(
          lambda signal=signal, connection=connection: getattr(
              target, signal).disconnect(connection))
    for held, (prop, _, _) in offer['properties'].items():
      def changed(propertyName: str, instance: Any) -> None:
        self._sendChanged(path, name, offer, propertyName)

      prop.watch(target, changed)
      offer['links'].append(
          lambda prop=prop, changed=changed: prop.unwatch(target, changed))

  def _sendSignal(self, path: str, interface: str, signal: str,
                  values: List[Any], hints: List[Any]) -> None:
    """Sends a signal out from a path under the interface, each value
    written as its hint names: over D-Bus, or over the carrier to the
    programs listening."""
    carrier = self.__exporter_carrier__
    if carrier is not None:
      carrier.emitSignal(path, interface, signal, values, hints)
      return
    message = QDBusMessage.createSignal(path, interface, signal)
    message.setArguments(QList[QVariant](
        [DBusTypes.marshal(value, hint)
         for value, hint in zip(values, hints)]))
    self.__exporter_bus__.send(message)

  def _sendChanged(self, path: str, interface: str,
                   offer: Dict[str, Any], name: str) -> None:
    """Sends 'PropertiesChanged' from a path for a property just set,
    with its new value, as D-Bus asks."""
    if name not in offer['properties']:
      return
    self._sendSignal(path, PROPERTIES, 'PropertiesChanged',
                     [interface, {name: self._typedOf(offer, name)}, []],
                     [str, typing.Dict[str, typing.Any],
                      typing.List[str]])
