"""
QRemoteObjectSourceBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectsource_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QRemoteObjectSourceBase to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QMap, QMetaObject, QObject, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QVariant
  from . import QRemoteObjectRootSource, QRemoteObjectSourceIo
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRemoteObjectSourceBase(QObject):
  """
  The cute side of Qt's QRemoteObjectSourceBase: a plain Python object
  standing in front of one C++ QRemoteObjectSourceBase.

  It is built on the cute 'QObject', as Qt's QRemoteObjectSourceBase is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QRemoteObjectSourceBase that has a ritual and that
  Python can call so far, 5 names in all: 'hasAdapter', 'name', 'isRoot',
  'marshalArgs', 'invoke'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QRemoteObjectSourceBase that Python can read are attributes, 6 in all:
  'm_object', 'm_adapter', 'm_api', 'm_marshalledArgs', 'm_objectChecksum',
  'd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRemoteObjectSourceBase::~QRemoteObjectSourceBase()': the
    destructor: Python never removes a C++ QRemoteObjectSourceBase.

  What has no ritual
  ------------------

  5 of the 11 functions Qt declares: 2 leans on 'QRemoteObjectPackets; 1 Qt's
  library has no name for it, and its code in Qt's source does not compile
  apart from its file; 1 leans on
  'qRegisterNormalizedMetaType_Qt__Orientation(QByteArray const&)', which
  Qt's source does not mark for use from outside Qt and has no code for that
  could be taken; 1 leans on 'QRemoteObjectSourceIo.

  What to expect
  --------------

  - The C++ QRemoteObjectSourceBase is created at the first use, not by
    'QRemoteObjectSourceBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRemoteObjectSourceBase.
  - Qt tells when it has removed the C++ QRemoteObjectSourceBase. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QRemoteObjectSourceBase that has no cute function yet,
    '__init__', 'handleMetaCall', 'resetObject', 'setConnections', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QRemoteObjectSourceBase, each a class in
  #  here as in C++.

  class Private(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRemoteObjectSourceBase::Private: a plain Python
    object standing in front of one C++ QRemoteObjectSourceBase::Private.

    C++ hands a QRemoteObjectSourceBase::Private around as a copy, so every
    C++ QRemoteObjectSourceBase::Private behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QRemoteObjectSourceBase::Private yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QRemoteObjectSourceBase::Private that Python can read are attributes, 6
    in all: 'm_sourceIo', 'm_listeners', 'codec', 'sentTypes', 'isDynamic',
    'root'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QRemoteObjectSourceBase::Private::~Private()': the destructor:
      Python removes its C++ QRemoteObjectSourceBase::Private by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QRemoteObjectSourceBase::Private is created at the first use,
      not by 'QRemoteObjectSourceBase::Private(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRemoteObjectSourceBase::Private back gives a copy
      the ritual made for Python, in a new cute
      QRemoteObjectSourceBase::Private.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QRemoteObjectRootSource = WAIT['QRemoteObjectRootSource']
      QRemoteObjectSourceIo = WAIT['QRemoteObjectSourceIo']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRemoteObjectSourceBase::Private'

    #  Qt's '~QRemoteObjectSourceBase::Private()'. Naming it makes this a
    #  value class: Python owns every C++ QRemoteObjectSourceBase::Private
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN23QRemoteObjectSourceBase7PrivateD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRemoteObjectSourceBase::Private, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    m_sourceIo = Field()
    m_listeners = Field()
    codec = Field()
    sentTypes = Field()
    isDynamic = Field()
    root = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_sourceIo.GET
    def _getM_sourceIo(self) -> Optional[QRemoteObjectSourceIo]:
      """
      Reads Qt's data member 'QRemoteObjectSourceIo *
      QRemoteObjectSourceBase::Private::m_sourceIo'.
      """
      #  reads the data member QRemoteObjectSourceIo *
      #      QRemoteObjectSourceBase::Private::m_sourceIo
      address = self.uglySide.call(
          'ritual_get_23QRemoteObjectSourceBase7Private10m_sourceIo',
      )
      from . import QRemoteObjectSourceIo
      return QRemoteObjectSourceIo._cuteAt(address)

    @m_listeners.GET
    def _getM_listeners(self) -> QList[QtROIoDeviceBase]:
      """
      Reads Qt's data member 'QList<QtROIoDeviceBase *>
      QRemoteObjectSourceBase::Private::m_listeners' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QRemoteObjectSourceBase::Private. It keeps this object alive while it
      is held.
      """
      #  reads the data member QList<QtROIoDeviceBase *>
      #      QRemoteObjectSourceBase::Private::m_listeners
      address = self.uglySide.call(
          'ritual_get_23QRemoteObjectSourceBase7Private11m_listeners',
      )
      from . import QtROIoDeviceBase
      return QList[QtROIoDeviceBase]._cuteInside(address, self)

    @codec.GET
    def _getCodec(self) -> Optional[QRemoteObjectPackets.CodecBase]:
      """
      Reads Qt's data member 'QRemoteObjectPackets::CodecBase *
      QRemoteObjectSourceBase::Private::codec'.
      """
      #  reads the data member QRemoteObjectPackets::CodecBase *
      #      QRemoteObjectSourceBase::Private::codec
      address = self.uglySide.call(
          'ritual_get_23QRemoteObjectSourceBase7Private5codec',
      )
      return QRemoteObjectPackets.CodecBase._cuteAt(address)

    @sentTypes.GET
    def _getSentTypes(self) -> QSet[str]:
      """
      Reads Qt's data member 'QSet<QString>
      QRemoteObjectSourceBase::Private::sentTypes' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QRemoteObjectSourceBase::Private. It keeps this object alive while it
      is held.
      """
      #  reads the data member QSet<QString>
      #      QRemoteObjectSourceBase::Private::sentTypes
      address = self.uglySide.call(
          'ritual_get_23QRemoteObjectSourceBase7Private9sentTypes',
      )
      return QSet[str]._cuteInside(address, self)

    @isDynamic.GET
    def _getIsDynamic(self) -> bool:
      """
      Reads Qt's data member 'bool
      QRemoteObjectSourceBase::Private::isDynamic'.
      """
      #  reads the data member bool
      #      QRemoteObjectSourceBase::Private::isDynamic
      return self.uglySide.call(
          'ritual_get_23QRemoteObjectSourceBase7Private9isDynamic',
      )

    @root.GET
    def _getRoot(self) -> Optional[QRemoteObjectRootSource]:
      """
      Reads Qt's data member 'QRemoteObjectRootSource *
      QRemoteObjectSourceBase::Private::root'.
      """
      #  reads the data member QRemoteObjectRootSource *
      #      QRemoteObjectSourceBase::Private::root
      address = self.uglySide.call(
          'ritual_get_23QRemoteObjectSourceBase7Private4root',
      )
      from . import QRemoteObjectRootSource
      return QRemoteObjectRootSource._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_sourceIo.SET
    def _setM_sourceIo(self, value: QRemoteObjectSourceIo) -> None:
      """
      Writes Qt's data member 'QRemoteObjectSourceIo *
      QRemoteObjectSourceBase::Private::m_sourceIo'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QRemoteObjectSourceIo
      if not isinstance(value, (QRemoteObjectSourceIo, NoneType)):
        raise TypeException(
            'm_sourceIo', value, QRemoteObjectSourceIo, NoneType)
      #  writes the data member QRemoteObjectSourceIo *
      #      QRemoteObjectSourceBase::Private::m_sourceIo
      self.uglySide.call(
          'ritual_set_23QRemoteObjectSourceBase7Private10m_sourceIo',
          self._addressOf(value),
      )

    @m_listeners.SET
    def _setM_listeners(self, value: QList[QtROIoDeviceBase]) -> None:
      """
      Writes Qt's data member 'QList<QtROIoDeviceBase *>
      QRemoteObjectSourceBase::Private::m_listeners'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QtROIoDeviceBase
      if isinstance(value, (list, tuple)):
        value = QList[QtROIoDeviceBase](value)
      if not isinstance(value, QList[QtROIoDeviceBase]):
        raise TypeException('m_listeners', value, QList[QtROIoDeviceBase])
      #  writes the data member QList<QtROIoDeviceBase *>
      #      QRemoteObjectSourceBase::Private::m_listeners
      self.uglySide.call(
          'ritual_set_23QRemoteObjectSourceBase7Private11m_listeners',
          self._valueOf(value),
      )

    @codec.SET
    def _setCodec(self, value: QRemoteObjectPackets.CodecBase) -> None:
      """
      Writes Qt's data member 'QRemoteObjectPackets::CodecBase *
      QRemoteObjectSourceBase::Private::codec'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QRemoteObjectPackets.CodecBase, NoneType)):
        raise TypeException(
            'codec', value, QRemoteObjectPackets.CodecBase, NoneType)
      #  writes the data member QRemoteObjectPackets::CodecBase *
      #      QRemoteObjectSourceBase::Private::codec
      self.uglySide.call(
          'ritual_set_23QRemoteObjectSourceBase7Private5codec',
          self._addressOf(value),
      )

    @sentTypes.SET
    def _setSentTypes(self, value: QSet[str]) -> None:
      """
      Writes Qt's data member 'QSet<QString>
      QRemoteObjectSourceBase::Private::sentTypes'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QSet[str](value)
      if not isinstance(value, QSet[str]):
        raise TypeException('sentTypes', value, QSet[str])
      #  writes the data member QSet<QString>
      #      QRemoteObjectSourceBase::Private::sentTypes
      self.uglySide.call(
          'ritual_set_23QRemoteObjectSourceBase7Private9sentTypes',
          self._valueOf(value),
      )

    @isDynamic.SET
    def _setIsDynamic(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QRemoteObjectSourceBase::Private::isDynamic'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isDynamic', value, bool)
      #  writes the data member bool
      #      QRemoteObjectSourceBase::Private::isDynamic
      self.uglySide.call(
          'ritual_set_23QRemoteObjectSourceBase7Private9isDynamic', value,
      )

    @root.SET
    def _setRoot(self, value: QRemoteObjectRootSource) -> None:
      """
      Writes Qt's data member 'QRemoteObjectRootSource *
      QRemoteObjectSourceBase::Private::root'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QRemoteObjectRootSource
      if not isinstance(value, (QRemoteObjectRootSource, NoneType)):
        raise TypeException('root', value, QRemoteObjectRootSource, NoneType)
      #  writes the data member QRemoteObjectRootSource *
      #      QRemoteObjectSourceBase::Private::root
      self.uglySide.call(
          'ritual_set_23QRemoteObjectSourceBase7Private4root',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Private:
      """
      Gives a new QRemoteObjectSourceBase::Private made by Qt's copy
      constructor: a C++ QRemoteObjectSourceBase::Private of its own, which
      Python owns, holding what this one holds.
      """
      return QRemoteObjectSourceBase.Private(self)

    def __deepcopy__(self, memo: dict) -> Private:
      """As '__copy__': C++ copies a QRemoteObjectSourceBase::Private whole."""
      return QRemoteObjectSourceBase.Private(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QRemoteObjectSourceIo, QRemoteObjectRootSource)
    @overload(QRemoteObjectSourceIo, NoneType)
    @overload(NoneType, QRemoteObjectRootSource)
    @overload(NoneType, NoneType)
    def __init__(
        self,
        io: Optional[QRemoteObjectSourceIo],
        root: Optional[QRemoteObjectRootSource],
    ) -> None:
      """
      Notes what was given, for Qt's
      'QRemoteObjectSourceBase::Private::Private(QRemoteObjectSourceIo *io,
      QRemoteObjectRootSource *root)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qremoteobjectsourcebase-private.html#Private

      Parameters
      ----------

      io : Optional[QRemoteObjectSourceIo]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      root : Optional[QRemoteObjectRootSource]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QRemoteObjectSourceBase::Private::Private(QRemoteObjectSourceIo *io,
      #      QRemoteObjectRootSource *root)
      self._noteCreation(
          QRemoteObjectSourceBase.Private, lambda: Rituals.callFrom(
              'QtRemoteObjects',
              'ritual_ZN23QRemoteObjectSourceBase7PrivateC1EP21QRemoteObjec'
              'tSourceIoP23QRemoteObjectRootSource', self._addressOf(io),
              self._addressOf(root)))

    @overload(THIS)
    def __init__(self, other: QRemoteObjectSourceBase.Private) -> None:
      """
      Notes what was given, for Qt's
      'QRemoteObjectSourceBase::Private::Private(const
      QRemoteObjectSourceBase::Private &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qremoteobjectsourcebase-private.html#Private

      Parameters
      ----------

      other : QRemoteObjectSourceBase.Private
        Passed on as a value: Qt reads the C++
        QRemoteObjectSourceBase::Private, which stays Python's own.
      """
      #  QRemoteObjectSourceBase::Private::Private(const
      #      QRemoteObjectSourceBase::Private &other)
      self._noteCreation(
          QRemoteObjectSourceBase.Private, lambda: Rituals.callFrom(
              'QtRemoteObjects',
              'ritual_ZN23QRemoteObjectSourceBase7PrivateC1ERKS0_',
              self._valueOf(other)))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRemoteObjectSourceBase'

  #  A C++ QRemoteObjectSourceBase Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRemoteObjectSourceBase'

  #  The functions Qt calls itself that QRemoteObjectSourceBase is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'name': (
          ('_ZNK23QRemoteObjectSourceBase4nameEv',
           ('address', 'text', ''),
           ()),
      ),
      'isRoot': (
          ('_ZNK23QRemoteObjectSourceBase6isRootEv',
           ('bool', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRemoteObjectSourceBase, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_object = Field()
  m_adapter = Field()
  m_api = Field()
  m_marshalledArgs = Field()
  m_objectChecksum = Field()
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_object.GET
  def _getM_object(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QRemoteObjectSourceBase::m_object'.
    """
    #  reads the data member QObject * QRemoteObjectSourceBase::m_object
    address = self.uglySide.call(
        'ritual_get_23QRemoteObjectSourceBase8m_object',
    )
    return QObject._cuteAt(address)

  @m_adapter.GET
  def _getM_adapter(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QRemoteObjectSourceBase::m_adapter'.
    """
    #  reads the data member QObject * QRemoteObjectSourceBase::m_adapter
    address = self.uglySide.call(
        'ritual_get_23QRemoteObjectSourceBase9m_adapter',
    )
    return QObject._cuteAt(address)

  @m_api.GET
  def _getM_api(self) -> Optional[SourceApiMap]:
    """
    Reads Qt's data member 'const SourceApiMap *
    QRemoteObjectSourceBase::m_api'.
    """
    #  reads the data member const SourceApiMap *
    #      QRemoteObjectSourceBase::m_api
    address = self.uglySide.call(
        'ritual_get_23QRemoteObjectSourceBase5m_api',
    )
    from . import SourceApiMap
    return SourceApiMap._cuteAt(address)

  @m_marshalledArgs.GET
  def _getM_marshalledArgs(self) -> QList[QVariant]:
    """
    Reads Qt's data member 'QVariantList
    QRemoteObjectSourceBase::m_marshalledArgs' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QRemoteObjectSourceBase. It keeps this object alive while it is held.
    """
    #  reads the data member QVariantList
    #      QRemoteObjectSourceBase::m_marshalledArgs
    address = self.uglySide.call(
        'ritual_get_23QRemoteObjectSourceBase16m_marshalledArgs',
    )
    from ..QtCore import QVariant
    return QList[QVariant]._cuteInside(address, self)

  @m_objectChecksum.GET
  def _getM_objectChecksum(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QRemoteObjectSourceBase::m_objectChecksum' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QRemoteObjectSourceBase. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QRemoteObjectSourceBase::m_objectChecksum
    address = self.uglySide.call(
        'ritual_get_23QRemoteObjectSourceBase16m_objectChecksum',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @d.GET
  def _getD(self) -> Optional[Private]:
    """
    Reads Qt's data member 'QRemoteObjectSourceBase::Private *
    QRemoteObjectSourceBase::d'.
    """
    #  reads the data member Private * QRemoteObjectSourceBase::d
    address = self.uglySide.call('ritual_get_23QRemoteObjectSourceBase1d')
    return QRemoteObjectSourceBase.Private._cuteAt(address)

  def hasAdapter(self) -> bool:
    """
    Calls Qt's 'bool QRemoteObjectSourceBase::hasAdapter() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectsourcebase.html#hasAdapter
    """
    #  bool QRemoteObjectSourceBase::hasAdapter() const
    return self.uglySide.call(
        'ritual_ZNK23QRemoteObjectSourceBase10hasAdapterEv',
    )

  @abstract
  def name(self) -> str:
    """
    Qt's 'QString QRemoteObjectSourceBase::name() const', an abstract method:
    a class built on QRemoteObjectSourceBase writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qremoteobjectsourcebase.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """

  @abstract
  def isRoot(self) -> bool:
    """
    Qt's 'bool QRemoteObjectSourceBase::isRoot() const', an abstract method:
    a class built on QRemoteObjectSourceBase writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectsourcebase.html#isRoot
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_object.SET
  def _setM_object(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QRemoteObjectSourceBase::m_object'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('m_object', value, QObject, NoneType)
    #  writes the data member QObject * QRemoteObjectSourceBase::m_object
    self.uglySide.call(
        'ritual_set_23QRemoteObjectSourceBase8m_object',
        self._addressOf(value, 'QObject'),
    )

  @m_adapter.SET
  def _setM_adapter(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QRemoteObjectSourceBase::m_adapter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('m_adapter', value, QObject, NoneType)
    #  writes the data member QObject * QRemoteObjectSourceBase::m_adapter
    self.uglySide.call(
        'ritual_set_23QRemoteObjectSourceBase9m_adapter',
        self._addressOf(value, 'QObject'),
    )

  @m_api.SET
  def _setM_api(self, value: SourceApiMap) -> None:
    """
    Writes Qt's data member 'const SourceApiMap *
    QRemoteObjectSourceBase::m_api'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import SourceApiMap
    if not isinstance(value, (SourceApiMap, NoneType)):
      raise TypeException('m_api', value, SourceApiMap, NoneType)
    #  writes the data member const SourceApiMap *
    #      QRemoteObjectSourceBase::m_api
    self.uglySide.call(
        'ritual_set_23QRemoteObjectSourceBase5m_api', self._addressOf(value),
    )

  @m_marshalledArgs.SET
  def _setM_marshalledArgs(self, value: QList[QVariant]) -> None:
    """
    Writes Qt's data member 'QVariantList
    QRemoteObjectSourceBase::m_marshalledArgs'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QList[QVariant](value)
    if not isinstance(value, QList[QVariant]):
      raise TypeException('m_marshalledArgs', value, QList[QVariant])
    #  writes the data member QVariantList
    #      QRemoteObjectSourceBase::m_marshalledArgs
    self.uglySide.call(
        'ritual_set_23QRemoteObjectSourceBase16m_marshalledArgs',
        self._valueOf(value),
    )

  @m_objectChecksum.SET
  def _setM_objectChecksum(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QRemoteObjectSourceBase::m_objectChecksum'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_objectChecksum', value, QByteArray)
    #  writes the data member QByteArray
    #      QRemoteObjectSourceBase::m_objectChecksum
    self.uglySide.call(
        'ritual_set_23QRemoteObjectSourceBase16m_objectChecksum',
        self._valueOf(value),
    )

  @d.SET
  def _setD(self, value: Private) -> None:
    """
    Writes Qt's data member 'QRemoteObjectSourceBase::Private *
    QRemoteObjectSourceBase::d'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QRemoteObjectSourceBase.Private, NoneType)):
      raise TypeException(
          'd', value, QRemoteObjectSourceBase.Private, NoneType)
    #  writes the data member Private * QRemoteObjectSourceBase::d
    self.uglySide.call(
        'ritual_set_23QRemoteObjectSourceBase1d', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QRemoteObjectSourceBase::QRemoteObjectSourceBase(QObject *object,
    Private *d, const SourceApiMap *a2, QObject *adapter)': leans on
    'qRegisterNormalizedMetaType_Qt__Orientation(QByteArray const&)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QRemoteObjectSourceBase.__init__' has no cute function yet. Qt's "
        "'QRemoteObjectSourceBase::QRemoteObjectSourceBase(QObject *object, "
        "Private *d, const SourceApiMap *a2, QObject *adapter)': leans on "
        "'qRegisterNormalizedMetaType_Qt__Orientation(QByteArray const&)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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

  @overload(int, object)
  def marshalArgs(self, index: int, a: object) -> Optional[int]:
    """
    Calls Qt's 'QVariantList *QRemoteObjectSourceBase::marshalArgs(int index,
    void **a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectsourcebase.html#marshalArgs

    Parameters
    ----------

    index : int
      Passed on as it is.

    a : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QVariantList *', as a number; None when Qt
      gave back no address.
    """
    #  QVariantList *QRemoteObjectSourceBase::marshalArgs(int index, void
    #      **a)
    a = self._memoryOf(a, ctypes.c_void_p, True)
    return self.uglySide.call(
        'ritual_ZN23QRemoteObjectSourceBase11marshalArgsEiPPv', index, a[0],
    )

  @overload(QMetaObject.Call, int, QList[QVariant])
  @overload(QMetaObject.Call, int, QList[QVariant], QVariant)
  @overload(QMetaObject.Call, int, QList[QVariant], NoneType)
  def invoke(
      self,
      c: QMetaObject.Call,
      index: int,
      args: QList[QVariant],
      returnValue: Optional[QVariant] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QRemoteObjectSourceBase::invoke(QMetaObject::Call c, int
    index, const QVariantList &args, QVariant *returnValue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectsourcebase.html#invoke

    Parameters
    ----------

    c : QMetaObject.Call
      Passed on as its number.

    index : int
      Passed on as it is.

    args : QList[QVariant]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    returnValue : Optional[QVariant]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  bool QRemoteObjectSourceBase::invoke(QMetaObject::Call c, int index,
    #      const QVariantList &args, QVariant *returnValue)
    return self.uglySide.call(
        'ritual_ZN23QRemoteObjectSourceBase6invokeEN11QMetaObject4CallEiRK5'
        'QListI8QVariantEPS3_',
        c.value, index, self._valueOf(args), self._addressOf(returnValue),
    )

  @staticmethod
  def handleMetaCall(*__, **_) -> Never:
    """
    Qt's 'void QRemoteObjectSourceBase::handleMetaCall(int index,
    QMetaObject::Call call, void **a)': leans on
    'QRemoteObjectPackets::CodecBase::send(QList<QtROIoDeviceBase*> const&)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QRemoteObjectSourceBase.handleMetaCall' has no cute function yet. "
        "Qt's 'void QRemoteObjectSourceBase::handleMetaCall(int index, "
        "QMetaObject::Call call, void **a)': leans on "
        "'QRemoteObjectPackets::CodecBase::send(QList<QtROIoDeviceBase*> "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def resetObject(*__, **_) -> Never:
    """
    Qt's 'void QRemoteObjectSourceBase::resetObject(QObject *newObject)':
    leans on 'QRemoteObjectSourceIo::remoteObjectAdded(std::pair<QString,
    QRemoteObjectSourceLocationInfo> const&)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QRemoteObjectSourceBase.resetObject' has no cute function yet. "
        "Qt's 'void QRemoteObjectSourceBase::resetObject(QObject "
        "*newObject)': leans on "
        "'QRemoteObjectSourceIo::remoteObjectAdded(std::pair<QString, "
        "QRemoteObjectSourceLocationInfo> const&)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def setConnections(*__, **_) -> Never:
    """
    Qt's 'void QRemoteObjectSourceBase::setConnections()': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: use of undeclared identifier 'qtro_is_cloned_method'.
    """
    raise NotImplementedError(
        "'QRemoteObjectSourceBase.setConnections' has no cute function yet. "
        "Qt's 'void QRemoteObjectSourceBase::setConnections()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'qtro_is_cloned_method'.")


#  Qt's 'QMap<QString, QRemoteObjectSourceBase *>': the QMap from text to
#  QRemoteObjectSourceBase, which 'QMap[str, QRemoteObjectSourceBase]' gives.
#  It is completed here, in the file of the class of its values.
QMap.createKind(
    str, QRemoteObjectSourceBase, 'address',
    make='ritual_map_make_QMap_QString_QRemoteObjectSourceBase_ptr',
    put='ritual_map_put_QMap_QString_QRemoteObjectSourceBase_ptr',
    size='ritual_map_size_QMap_QString_QRemoteObjectSourceBase_ptr',
    key='ritual_map_key_QMap_QString_QRemoteObjectSourceBase_ptr',
    value='ritual_map_value_QMap_QString_QRemoteObjectSourceBase_ptr',
    has='ritual_map_has_QMap_QString_QRemoteObjectSourceBase_ptr',
    get='ritual_map_get_QMap_QString_QRemoteObjectSourceBase_ptr',
    drop='ritual_map_drop_QMap_QString_QRemoteObjectSourceBase_ptr',
)
