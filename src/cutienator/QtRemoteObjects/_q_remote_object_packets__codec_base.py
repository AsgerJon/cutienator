"""
QRemoteObjectPackets::CodecBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectpacket_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QRemoteObjectPackets::CodecBase to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSet
from . import QRemoteObjectPackets

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QByteArray, QDataStream, QVariant
  from . import QRemoteObjectRootSource, QRemoteObjectSourceBase
  from . import QtROIoDeviceBase
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDataStream = WAIT['QDataStream']
  QRemoteObjectRootSource = WAIT['QRemoteObjectRootSource']
  QRemoteObjectSourceBase = WAIT['QRemoteObjectSourceBase']
  QVariant = WAIT['QVariant']
  QtROIoDeviceBase = WAIT['QtROIoDeviceBase']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class CodecBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRemoteObjectPackets::CodecBase: a plain Python
  object standing in front of one C++ QRemoteObjectPackets::CodecBase.

  What exists
  -----------

  Every function of Qt's QRemoteObjectPackets::CodecBase that has a ritual
  and that Python can call so far, 21 names in all:
  'serializeObjectListPacket', 'deserializeObjectListPacket',
  'serializeInitPacket', 'serializeInitDynamicPacket',
  'serializePropertyChangePacket', 'deserializePropertyChangePacket',
  'serializeProperty', 'serializePingPacket', 'serializePongPacket',
  'serializeInvokePacket', 'deserializeInvokePacket',
  'serializeInvokeReplyPacket', 'serializeHandshakePacket',
  'serializeRemoveObjectPacket', 'serializeAddObjectPacket',
  'deserializeAddObjectPacket', 'deserializeInitPacket',
  'deserializeInvokeReplyPacket', 'send', 'getPayload', 'reset'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRemoteObjectPackets::CodecBase::CodecBase(CodecBase &&a0)': takes
    a type Python has no way to hand over yet.
  - Qt's 'CodecBase &QRemoteObjectPackets::CodecBase::operator=(const
    CodecBase &a0)': assignment: Python binds a name and has no operator for
    it.
  - Qt's 'CodecBase &QRemoteObjectPackets::CodecBase::operator=(CodecBase
    &&a0)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QRemoteObjectPackets::CodecBase::~CodecBase()': the destructor:
    Python never removes a C++ QRemoteObjectPackets::CodecBase.

  What has no ritual
  ------------------

  1 of the 29 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QRemoteObjectPackets::CodecBase is created at the first use, not
    by 'QRemoteObjectPackets::CodecBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRemoteObjectPackets::CodecBase.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRemoteObjectPackets::CodecBase'

  #  A C++ QRemoteObjectPackets::CodecBase Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRemoteObjectPackets_CodecBase'

  #  The functions Qt calls itself that QRemoteObjectPackets::CodecBase is
  #  the first to declare and that cannot be handed to Python yet, each as Qt
  #  declares it. A class of a program that writes one of them anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'deserializeObjectListPacket': (
          'void '
          'QRemoteObjectPackets::CodecBase::deserializeObjectListPacket(QDa'
          'taStream &, ObjectInfoList &)',
      ),
      'deserializeInvokePacket': (
          'void '
          'QRemoteObjectPackets::CodecBase::deserializeInvokePacket(QDataSt'
          'ream &, int &, int &, QVariantList &, int &, int &)',
      ),
      'deserializeInitPacket': (
          'void '
          'QRemoteObjectPackets::CodecBase::deserializeInitPacket(QDataStre'
          'am &, QVariantList &)',
      ),
  }

  #  The functions Qt calls itself that QRemoteObjectPackets::CodecBase is
  #  the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'serializeObjectListPacket': (
          ('_ZN20QRemoteObjectPackets9CodecBase25serializeObjectListPacketE'
           'RK5QListINS_10ObjectInfoEE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'list',
                'QList|QtRemoteObjects:QRemoteObjectPackets.ObjectInfo'),
           )),
      ),
      'serializeInitPacket': (
          ('_ZN20QRemoteObjectPackets9CodecBase19serializeInitPacketEPK23QR'
           'emoteObjectRootSource',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtRemoteObjects:QRemoteObjectRootSource'),
           )),
      ),
      'serializeInitDynamicPacket': (
          ('_ZN20QRemoteObjectPackets9CodecBase26serializeInitDynamicPacket'
           'EPK23QRemoteObjectRootSource',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtRemoteObjects:QRemoteObjectRootSource'),
           )),
      ),
      'serializePropertyChangePacket': (
          ('_ZN20QRemoteObjectPackets9CodecBase29serializePropertyChangePac'
           'ketEP23QRemoteObjectSourceBasei',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtRemoteObjects:QRemoteObjectSourceBase'),
               ('int', 'number', ''),
           )),
      ),
      'deserializePropertyChangePacket': (
          ('_ZN20QRemoteObjectPackets9CodecBase31deserializePropertyChangeP'
           'acketER11QDataStreamRiR8QVariant',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QDataStream'),
               ('address', 'number reference', 'int'),
               ('address', 'address', 'QtCore:QVariant'),
           )),
      ),
      'serializeProperty': (
          ('_ZN20QRemoteObjectPackets9CodecBase17serializePropertyEPK23QRem'
           'oteObjectSourceBasei',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtRemoteObjects:QRemoteObjectSourceBase'),
               ('int', 'number', ''),
           )),
      ),
      'serializePingPacket': (
          ('_ZN20QRemoteObjectPackets9CodecBase19serializePingPacketERK7QSt'
           'ring',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'serializePongPacket': (
          ('_ZN20QRemoteObjectPackets9CodecBase19serializePongPacketERK7QSt'
           'ring',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'serializeInvokePacket': (
          ('_ZN20QRemoteObjectPackets9CodecBase21serializeInvokePacketERK7Q'
           'StringiiRK5QListI8QVariantEii',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('address', 'list', 'QList|QtCore:QVariant'),
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'serializeInvokeReplyPacket': (
          ('_ZN20QRemoteObjectPackets9CodecBase26serializeInvokeReplyPacket'
           'ERK7QStringiRK8QVariant',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
      'serializeHandshakePacket': (
          ('_ZN20QRemoteObjectPackets9CodecBase24serializeHandshakePacketEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'serializeRemoveObjectPacket': (
          ('_ZN20QRemoteObjectPackets9CodecBase27serializeRemoveObjectPacke'
           'tERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'serializeAddObjectPacket': (
          ('_ZN20QRemoteObjectPackets9CodecBase24serializeAddObjectPacketER'
           'K7QStringb',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
               ('bool', 'number', ''),
           )),
      ),
      'deserializeAddObjectPacket': (
          ('_ZN20QRemoteObjectPackets9CodecBase26deserializeAddObjectPacket'
           'ER11QDataStreamRb',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QDataStream'),
               ('address', 'number reference', 'bool'),
           )),
      ),
      'deserializeInvokeReplyPacket': (
          ('_ZN20QRemoteObjectPackets9CodecBase28deserializeInvokeReplyPack'
           'etER11QDataStreamRiR8QVariant',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QDataStream'),
               ('address', 'number reference', 'int'),
               ('address', 'address', 'QtCore:QVariant'),
           )),
      ),
      'getPayload': (
          ('_ZN20QRemoteObjectPackets9CodecBase10getPayloadEv',
           ('address', 'value', 'QtCore:QByteArray'),
           ()),
      ),
      'reset': (
          ('_ZN20QRemoteObjectPackets9CodecBase5resetEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRemoteObjectPackets::CodecBase::CodecBase()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-codecbase.html#CodecBase
    """
    #  QRemoteObjectPackets::CodecBase::CodecBase()
    self._noteCreation(CodecBase, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN20QRemoteObjectPackets9CodecBaseC1Ev',
    ))

  @overload(THIS)
  def __init__(self, a0: CodecBase) -> None:
    """
    Notes what was given, for Qt's
    'QRemoteObjectPackets::CodecBase::CodecBase(const CodecBase &a0)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-codecbase.html#CodecBase

    Parameters
    ----------

    a0 : CodecBase
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QRemoteObjectPackets::CodecBase::CodecBase(const CodecBase &a0)
    self._noteCreation(CodecBase, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN20QRemoteObjectPackets9CodecBaseC1ERKS0_',
        self._addressOf(a0),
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

  @overload(QList[WAIT['QRemoteObjectPackets.ObjectInfo']])
  @abstract
  def serializeObjectListPacket(
      self,
      objects: QList[QRemoteObjectPackets.ObjectInfo],
  ) -> None:
    """
    Qt's 'void
    QRemoteObjectPackets::CodecBase::serializeObjectListPacket(const
    ObjectInfoList &a0)', an abstract method: a class built on CodecBase
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-codecbase.html

    Parameters
    ----------

    objects : QList[QRemoteObjectPackets.ObjectInfo]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """

  @overload(QDataStream, QList[WAIT['QRemoteObjectPackets.ObjectInfo']])
  @abstract
  def deserializeObjectListPacket(
      self,
      in_: QDataStream,
      objects: QList[QRemoteObjectPackets.ObjectInfo],
  ) -> QList[QRemoteObjectPackets.ObjectInfo]:
    """
    Qt's 'void
    QRemoteObjectPackets::CodecBase::deserializeObjectListPacket(QDataStream
    &in, ObjectInfoList &a1)', an abstract method: a class built on CodecBase
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-codecbase.html

    Parameters
    ----------

    in_ : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    objects : QList[QRemoteObjectPackets.ObjectInfo]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    Returns
    -------

    QList[QRemoteObjectPackets.ObjectInfo]
      What 'objects' are to hold, in that order.
    """

  @overload(QRemoteObjectRootSource)
  @overload(NoneType)
  @abstract
  def serializeInitPacket(
      self,
      source: Optional[QRemoteObjectRootSource],
  ) -> None:
    """
    Qt's 'void QRemoteObjectPackets::CodecBase::serializeInitPacket(const
    QRemoteObjectRootSource *a0)', an abstract method: a class built on
    CodecBase writes it, and Qt calls what it wrote. worktoy's '@abstract'
    makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-codecbase.html

    Parameters
    ----------

    source : Optional[QRemoteObjectRootSource]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QRemoteObjectRootSource)
  @overload(NoneType)
  @abstract
  def serializeInitDynamicPacket(
      self,
      source: Optional[QRemoteObjectRootSource],
  ) -> None:
    """
    Qt's 'void
    QRemoteObjectPackets::CodecBase::serializeInitDynamicPacket(const
    QRemoteObjectRootSource *a0)', an abstract method: a class built on
    CodecBase writes it, and Qt calls what it wrote. worktoy's '@abstract'
    makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-codecbase.html

    Parameters
    ----------

    source : Optional[QRemoteObjectRootSource]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QRemoteObjectSourceBase, int)
  @overload(NoneType, int)
  @abstract
  def serializePropertyChangePacket(
      self,
      source: Optional[QRemoteObjectSourceBase],
      signalIndex: int,
  ) -> None:
    """
    Qt's 'void
    QRemoteObjectPackets::CodecBase::serializePropertyChangePacket(
    QRemoteObjectSourceBase *source, int signalIndex)', an abstract method: a
    class built on CodecBase writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-codecbase.html

    Parameters
    ----------

    source : Optional[QRemoteObjectSourceBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signalIndex : int
      Passed on as it is.
    """

  @overload(QDataStream, int, QVariant)
  @abstract
  def deserializePropertyChangePacket(
      self,
      in_: QDataStream,
      index: int,
      value: QVariant,
  ) -> int:
    """
    Qt's 'void
    QRemoteObjectPackets::CodecBase::deserializePropertyChangePacket(
    QDataStream &in, int &index, QVariant &value)', an abstract method: a
    class built on CodecBase writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-codecbase.html

    Parameters
    ----------

    in_ : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    index : int
      What Qt holds when it calls the method. The method gives back what it
      is to hold, after its result.

    value : QVariant
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    int
      What 'index' are to hold, in that order.
    """

  @overload(QRemoteObjectSourceBase, int)
  @overload(NoneType, int)
  @abstract
  def serializeProperty(
      self,
      source: Optional[QRemoteObjectSourceBase],
      internalIndex: int,
  ) -> None:
    """
    Qt's 'void QRemoteObjectPackets::CodecBase::serializeProperty(const
    QRemoteObjectSourceBase *source, int internalIndex)', an abstract method:
    a class built on CodecBase writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-codecbase.html

    Parameters
    ----------

    source : Optional[QRemoteObjectSourceBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    internalIndex : int
      Passed on as it is.
    """

  @overload(str)
  @abstract
  def serializePingPacket(self, name: str) -> None:
    """
    Qt's 'void QRemoteObjectPackets::CodecBase::serializePingPacket(const
    QString &name)', an abstract method: a class built on CodecBase writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-codecbase.html

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """

  @overload(str)
  @abstract
  def serializePongPacket(self, name: str) -> None:
    """
    Qt's 'void QRemoteObjectPackets::CodecBase::serializePongPacket(const
    QString &name)', an abstract method: a class built on CodecBase writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-codecbase.html

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """

  @overload(str, int, int, QList[QVariant], int, int)
  @abstract
  def serializeInvokePacket(
      self,
      name: str,
      call: int,
      index: int,
      args: QList[QVariant],
      serialId: int,
      propertyIndex: int,
  ) -> None:
    """
    Qt's 'void QRemoteObjectPackets::CodecBase::serializeInvokePacket(const
    QString &name, int call, int index, const QVariantList &args, int
    serialId, int propertyIndex)', an abstract method: a class built on
    CodecBase writes it, and Qt calls what it wrote. worktoy's '@abstract'
    makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-codecbase.html

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    call : int
      Passed on as it is.

    index : int
      Passed on as it is.

    args : QList[QVariant]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    serialId : int
      Passed on as it is.

    propertyIndex : int
      Passed on as it is.
    """

  @overload(QDataStream, int, int, QList[QVariant], int, int)
  @abstract
  def deserializeInvokePacket(
      self,
      in_: QDataStream,
      call: int,
      index: int,
      args: QList[QVariant],
      serialId: int,
      propertyIndex: int,
  ) -> Tuple[int, int, QList[QVariant], int, int]:
    """
    Qt's 'void
    QRemoteObjectPackets::CodecBase::deserializeInvokePacket(QDataStream &in,
    int &call, int &index, QVariantList &args, int &serialId, int
    &propertyIndex)', an abstract method: a class built on CodecBase writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-codecbase.html

    Parameters
    ----------

    in_ : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    call : int
      What Qt holds when it calls the method. The method gives back what it
      is to hold, after its result.

    index : int
      What Qt holds when it calls the method. The method gives back what it
      is to hold, after its result.

    args : QList[QVariant]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    serialId : int
      What Qt holds when it calls the method. The method gives back what it
      is to hold, after its result.

    propertyIndex : int
      What Qt holds when it calls the method. The method gives back what it
      is to hold, after its result.

    Returns
    -------

    Tuple[int, int, QList[QVariant], int, int]
      What 'call', 'index', 'args', 'serialId' and 'propertyIndex' are to
      hold, in that order.
    """

  @overload(str, int, QVariant)
  @abstract
  def serializeInvokeReplyPacket(
      self,
      name: str,
      ackedSerialId: int,
      value: QVariant,
  ) -> None:
    """
    Qt's 'void
    QRemoteObjectPackets::CodecBase::serializeInvokeReplyPacket(const QString
    &name, int ackedSerialId, const QVariant &value)', an abstract method: a
    class built on CodecBase writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-codecbase.html

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    ackedSerialId : int
      Passed on as it is.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """

  @abstract
  def serializeHandshakePacket(self) -> None:
    """
    Qt's 'void QRemoteObjectPackets::CodecBase::serializeHandshakePacket()',
    an abstract method: a class built on CodecBase writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-codecbase.html
    """

  @overload(str)
  @abstract
  def serializeRemoveObjectPacket(self, name: str) -> None:
    """
    Qt's 'void
    QRemoteObjectPackets::CodecBase::serializeRemoveObjectPacket(const
    QString &name)', an abstract method: a class built on CodecBase writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-codecbase.html

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """

  @overload(str, bool)
  @abstract
  def serializeAddObjectPacket(self, name: str, isDynamic: bool) -> None:
    """
    Qt's 'void
    QRemoteObjectPackets::CodecBase::serializeAddObjectPacket(const QString
    &name, bool isDynamic)', an abstract method: a class built on CodecBase
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-codecbase.html

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    isDynamic : bool
      Passed on as it is.
    """

  @overload(QDataStream, bool)
  @abstract
  def deserializeAddObjectPacket(
      self,
      ds: QDataStream,
      isDynamic: bool,
  ) -> bool:
    """
    Qt's 'void
    QRemoteObjectPackets::CodecBase::deserializeAddObjectPacket(QDataStream
    &a0, bool &isDynamic)', an abstract method: a class built on CodecBase
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-codecbase.html

    Parameters
    ----------

    ds : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    isDynamic : bool
      What Qt holds when it calls the method. The method gives back what it
      is to hold, after its result.

    Returns
    -------

    bool
      What 'isDynamic' are to hold, in that order.
    """

  @overload(QDataStream, QList[QVariant])
  @abstract
  def deserializeInitPacket(
      self,
      in_: QDataStream,
      values: QList[QVariant],
  ) -> QList[QVariant]:
    """
    Qt's 'void
    QRemoteObjectPackets::CodecBase::deserializeInitPacket(QDataStream &a0,
    QVariantList &a1)', an abstract method: a class built on CodecBase writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-codecbase.html

    Parameters
    ----------

    in_ : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    values : QList[QVariant]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    Returns
    -------

    QList[QVariant]
      What 'values' are to hold, in that order.
    """

  @overload(QDataStream, int, QVariant)
  @abstract
  def deserializeInvokeReplyPacket(
      self,
      in_: QDataStream,
      ackedSerialId: int,
      value: QVariant,
  ) -> int:
    """
    Qt's 'void
    QRemoteObjectPackets::CodecBase::deserializeInvokeReplyPacket(QDataStream
    &in, int &ackedSerialId, QVariant &value)', an abstract method: a class
    built on CodecBase writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-codecbase.html

    Parameters
    ----------

    in_ : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    ackedSerialId : int
      What Qt holds when it calls the method. The method gives back what it
      is to hold, after its result.

    value : QVariant
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    int
      What 'ackedSerialId' are to hold, in that order.
    """

  @overload(QSet[QtROIoDeviceBase])
  def send(self, connections: QSet[QtROIoDeviceBase]) -> None:
    """
    Calls Qt's 'void QRemoteObjectPackets::CodecBase::send(const
    QSet<QtROIoDeviceBase *> &connections)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-codecbase.html#send

    Parameters
    ----------

    connections : QSet[QtROIoDeviceBase]
      Passed on as a set of Qt: Qt reads the C++ set, which stays Python's
      own. A set, frozenset, list or tuple of Python is made into one first,
      and refused when an element does not fit.
    """
    #  void QRemoteObjectPackets::CodecBase::send(const QSet<QtROIoDeviceBase
    #      *> &connections)
    self.uglySide.call(
        'ritual_ZN20QRemoteObjectPackets9CodecBase4sendERK4QSetIP16QtROIoDe'
        'viceBaseE',
        self._valueOf(connections),
    )

  @overload(QtROIoDeviceBase)
  @overload(NoneType)
  def send(self, connection: Optional[QtROIoDeviceBase]) -> None:
    """
    Calls Qt's 'void QRemoteObjectPackets::CodecBase::send(QtROIoDeviceBase
    *connection)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-codecbase.html#send

    Parameters
    ----------

    connection : Optional[QtROIoDeviceBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRemoteObjectPackets::CodecBase::send(QtROIoDeviceBase
    #      *connection)
    self.uglySide.call(
        'ritual_ZN20QRemoteObjectPackets9CodecBase4sendEP16QtROIoDeviceBase',
        self._addressOf(connection),
    )

  @abstract
  def getPayload(self) -> QByteArray:
    """
    Qt's 'const QByteArray &QRemoteObjectPackets::CodecBase::getPayload()',
    an abstract method: a class built on CodecBase writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-codecbase.html#getPayload

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """

  def reset(self) -> None:
    """
    Calls Qt's 'void QRemoteObjectPackets::CodecBase::reset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-codecbase.html#reset
    """
    #  void QRemoteObjectPackets::CodecBase::reset()
    ritual = 'ritual_ZN20QRemoteObjectPackets9CodecBase5resetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QRemoteObjectPackets9CodecBase5resetEv'
    self.uglySide.call(ritual)
