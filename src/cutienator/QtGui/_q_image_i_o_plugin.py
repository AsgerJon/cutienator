"""
QImageIOPlugin binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qimageiohandler.h, Qt 6.12.0. Changes made here are lost, save
#  'capabilities', 'create', written by hand on 2026-12-15 and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, CuteFlags, WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QIODevice, QMetaObject
  from . import QImageIOHandler
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QIODevice = WAIT['QIODevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QImageIOPlugin(QObject):
  """
  The cute side of Qt's QImageIOPlugin: a plain Python object standing in
  front of one C++ QImageIOPlugin.

  It is built on the cute 'QObject', as Qt's QImageIOPlugin is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QImageIOPlugin that has a ritual and that Python can
  call so far, 4 names in all: 'metaObject', 'tr', 'capabilities', 'create'.
  It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QImageIOPlugin::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QImageIOPlugin::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QImageIOPlugin::~QImageIOPlugin()': the destructor: Python never
    removes a C++ QImageIOPlugin.

  What has no ritual
  ------------------

  2 of the 10 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QImageIOPlugin is created by 'QImageIOPlugin(...)' at once, as Qt
    watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QImageIOPlugin.
  - Qt tells when it has removed the C++ QImageIOPlugin. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QImageIOPlugin, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Capability(CuteFlags):
    """
    The flags enum 'QImageIOPlugin::Capability' of Qt, with the 3 names Qt
    gives in it. Qt names the type of its combinations
    'QImageIOPlugin::Capabilities'.
    """

    CanRead = 0x1
    CanWrite = 0x2
    CanReadIncremental = 0x4

  Capabilities = Capability

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QImageIOPlugin::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qimageioplugin.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QImageIOPlugin::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN14QImageIOPlugin2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QImageIOPlugin'

  #  A C++ QImageIOPlugin Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QImageIOPlugin'

  #  The functions Qt calls itself that QImageIOPlugin is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'capabilities': (
          ('_ZNK14QImageIOPlugin12capabilitiesEP9QIODeviceRK10QByteArray',
           ('int', 'flags', 'QtGui:QImageIOPlugin.Capability'),
           (
               ('address', 'address', 'QtCore:QIODevice'),
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'create': (
          ('_ZNK14QImageIOPlugin6createEP9QIODeviceRK10QByteArray',
           ('address', 'address', 'QtGui:QImageIOHandler'),
           (
               ('address', 'address', 'QtCore:QIODevice'),
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QImageIOPlugin::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimageioplugin.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QImageIOPlugin::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QImageIOPlugin10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(QIODevice, QByteArray)
  @overload(NoneType, QByteArray)
  @AbstractCute
  def capabilities(
      self,
      device: Optional[QIODevice],
      format: QByteArray,
  ) -> Capabilities:
    """
    Qt's 'Capabilities QImageIOPlugin::capabilities(QIODevice *device, const
    QByteArray &format) const', an abstract method: a class built on
    QImageIOPlugin writes it, and Qt calls what it wrote. No object is made
    of a class that leaves it unwritten; see 'AbstractCute'. Called on an
    eldritch object, one Qt made of a class of its own that writes the method
    in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qimageioplugin.html#capabilities

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object, which Qt reads for the call
      alone: it stays Python's own. None is passed on as no object.

    format : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Capabilities
      The value standing for the combination Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QImageIOPlugin, as
      'super().capabilities(device, format)': Qt has no 'capabilities' of its
      own to run.
    """
    #  Capabilities QImageIOPlugin::capabilities(QIODevice *device, const
    #      QByteArray &format) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QImageIOPlugin has no 'capabilities' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return QImageIOPlugin.Capabilities(self.uglySide.call(
        'ritual_ZNK14QImageIOPlugin12capabilitiesEP9QIODeviceRK10QByteArray',
        self._lentAddressOf(device), self._valueOf(format),
    ))

  @overload(QIODevice, QByteArray)
  @overload(NoneType, QByteArray)
  @AbstractCute
  def create(
      self,
      device: Optional[QIODevice],
      format: QByteArray,
  ) -> Optional[QImageIOHandler]:
    """
    Qt's 'QImageIOHandler *QImageIOPlugin::create(QIODevice *device, const
    QByteArray &format) const', an abstract method: a class built on
    QImageIOPlugin writes it, and Qt calls what it wrote. No object is made
    of a class that leaves it unwritten; see 'AbstractCute'. Called on an
    eldritch object, one Qt made of a class of its own that writes the method
    in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qimageioplugin.html#create

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object, which the handler goes on
      reading: it stays Python's own, and the handler holds it until it is
      handed another one, or goes. None is passed on as no object.

    format : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[QImageIOHandler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QImageIOPlugin, as
      'super().create(device, format)': Qt has no 'create' of its own to run.
    """
    #  QImageIOHandler *QImageIOPlugin::create(QIODevice *device, const
    #      QByteArray &format) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QImageIOPlugin has no 'create' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK14QImageIOPlugin6createEP9QIODeviceRK10QByteArray',
        self._lentAddressOf(device), self._valueOf(format),
    )
    from . import QImageIOHandler
    handler = QImageIOHandler._cuteAt(address)
    if handler is not None:
      handler._holdDevice(device)
    return handler

  @overload(QIODevice)
  @overload(NoneType)
  def create(
      self,
      device: Optional[QIODevice],
      format: Optional[QByteArray] = None,
  ) -> Optional[QImageIOHandler]:
    """
    Calls 'create' with 'format' left out, as Qt's header lets a program do.
    In a class of a program it calls what the class wrote: a class writes the
    longest form alone.

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object, which the handler goes on
      reading: it stays Python's own, and the handler holds it until it is
      handed another one, or goes. None is passed on as no object.

    format : Optional[QByteArray]
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own. May be left out, as in Qt: a new 'QByteArray()' is then passed on.

    Returns
    -------

    Optional[QImageIOHandler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called by 'super()' in a class of a program that writes 'create': Qt's
      QImageIOPlugin has none of its own to run.
    """
    if format is None:
      from ..QtCore import QByteArray
      format = QByteArray()
    return self._callFilled(QImageIOPlugin, 'create', device, format)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Calls Qt's 'QImageIOPlugin::QImageIOPlugin(QObject *parent)' at once: Qt
    watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qimageioplugin.html#QImageIOPlugin

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QImageIOPlugin::QImageIOPlugin(QObject *parent)
    self._noteCreation(QImageIOPlugin, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QImageIOPluginC1EP7QObject',
        self._addressOf(parent),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
