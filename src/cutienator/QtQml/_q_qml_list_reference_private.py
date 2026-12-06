"""
QQmlListReferencePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmllist_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlListReferencePrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from . import QQmlListReference
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlListReference = WAIT['QQmlListReference']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlListReferencePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlListReferencePrivate: a plain Python object
  standing in front of one C++ QQmlListReferencePrivate.

  C++ hands a QQmlListReferencePrivate around as a copy, so every C++
  QQmlListReferencePrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlListReferencePrivate that has a ritual and that
  Python can call so far, 4 names in all: 'addref', 'release', 'get',
  'elementType'. It can be made from Python, in 2 ways; see '__init__'. The
  data members of Qt's QQmlListReferencePrivate that Python can read are
  attributes, 4 in all: 'object', 'propertyType', 'refCount',
  'm_elementType'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlListReference QQmlListReferencePrivate::init(const
    QQmlListProperty<QObject> &a0, QMetaType a1)': names
    'QQmlListProperty<QObject>', which has no cute class yet.
  - Qt's 'QQmlListReferencePrivate::~QQmlListReferencePrivate()': the
    destructor: Python removes its C++ QQmlListReferencePrivate by it, and
    has no other use for it.
  - Qt's 'writes the data member QPointer<QObject>
    QQmlListReferencePrivate::object': a data member of a type Python has no
    way to hand over yet.

  What to expect
  --------------

  - The C++ QQmlListReferencePrivate is created at the first use, not by
    'QQmlListReferencePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlListReferencePrivate back gives a copy the ritual
    made for Python, in a new cute QQmlListReferencePrivate.
  - Each name of Qt's QQmlListReferencePrivate that has no cute function yet,
    'init', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQmlListReference)
  @overload(NoneType)
  def get(
      ref: Optional[QQmlListReference],
  ) -> Optional[QQmlListReferencePrivate]:
    """
    Calls Qt's 'QQmlListReferencePrivate
    *QQmlListReferencePrivate::get(QQmlListReference *ref)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmllistreferenceprivate.html#get

    Parameters
    ----------

    ref : Optional[QQmlListReference]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQmlListReferencePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlListReferencePrivate
    #      *QQmlListReferencePrivate::get(QQmlListReference *ref)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN24QQmlListReferencePrivate3getEP17QQmlListReference',
        CuteMixin._addressOf(ref),
    )
    return QQmlListReferencePrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlListReferencePrivate'

  #  Qt's '~QQmlListReferencePrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlListReferencePrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QQmlListReferencePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlListReferencePrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  object = Field()
  propertyType = Field()
  refCount = Field()
  m_elementType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @object.GET
  def _getObject(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QPointer<QObject>
    QQmlListReferencePrivate::object'.
    """
    #  reads the data member QPointer<QObject>
    #      QQmlListReferencePrivate::object
    address = self.uglySide.call(
        'ritual_get_24QQmlListReferencePrivate6object',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @propertyType.GET
  def _getPropertyType(self) -> QMetaType:
    """
    Reads Qt's data member 'QMetaType QQmlListReferencePrivate::propertyType'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQmlListReferencePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QMetaType QQmlListReferencePrivate::propertyType
    address = self.uglySide.call(
        'ritual_get_24QQmlListReferencePrivate12propertyType',
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteInside(address, self)

  @refCount.GET
  def _getRefCount(self) -> int:
    """
    Reads Qt's data member 'int QQmlListReferencePrivate::refCount'.
    """
    #  reads the data member int QQmlListReferencePrivate::refCount
    return self.uglySide.call(
        'ritual_get_24QQmlListReferencePrivate8refCount',
    )

  @m_elementType.GET
  def _getM_elementType(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject *
    QQmlListReferencePrivate::m_elementType'.
    """
    #  reads the data member const QMetaObject *
    #      QQmlListReferencePrivate::m_elementType
    address = self.uglySide.call(
        'ritual_get_24QQmlListReferencePrivate13m_elementType',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @propertyType.SET
  def _setPropertyType(self, value: QMetaType) -> None:
    """
    Writes Qt's data member 'QMetaType
    QQmlListReferencePrivate::propertyType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaType
    if not isinstance(value, QMetaType):
      raise TypeException('propertyType', value, QMetaType)
    #  writes the data member QMetaType
    #      QQmlListReferencePrivate::propertyType
    self.uglySide.call(
        'ritual_set_24QQmlListReferencePrivate12propertyType',
        self._valueOf(value),
    )

  @refCount.SET
  def _setRefCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlListReferencePrivate::refCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('refCount', value, int)
    #  writes the data member int QQmlListReferencePrivate::refCount
    self.uglySide.call(
        'ritual_set_24QQmlListReferencePrivate8refCount', value,
    )

  @m_elementType.SET
  def _setM_elementType(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject *
    QQmlListReferencePrivate::m_elementType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException('m_elementType', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject *
    #      QQmlListReferencePrivate::m_elementType
    self.uglySide.call(
        'ritual_set_24QQmlListReferencePrivate13m_elementType',
        self._addressOf(value, 'QMetaObject'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlListReferencePrivate:
    """
    Gives a new QQmlListReferencePrivate made by Qt's copy constructor: a C++
    QQmlListReferencePrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QQmlListReferencePrivate(self)

  def __deepcopy__(self, memo: dict) -> QQmlListReferencePrivate:
    """As '__copy__': C++ copies a QQmlListReferencePrivate whole."""
    return QQmlListReferencePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlListReferencePrivate::QQmlListReferencePrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmllistreferenceprivate.html
    """
    #  QQmlListReferencePrivate::QQmlListReferencePrivate()
    self._noteCreation(QQmlListReferencePrivate, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN24QQmlListReferencePrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlListReferencePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QQmlListReferencePrivate::QQmlListReferencePrivate(const
    QQmlListReferencePrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmllistreferenceprivate.html

    Parameters
    ----------

    other : QQmlListReferencePrivate
      Passed on as a value: Qt reads the C++ QQmlListReferencePrivate, which
      stays Python's own.
    """
    #  QQmlListReferencePrivate::QQmlListReferencePrivate(const
    #      QQmlListReferencePrivate &other)
    self._noteCreation(QQmlListReferencePrivate, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN24QQmlListReferencePrivateC1ERKS_',
        self._valueOf(other),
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

  def addref(self) -> None:
    """
    Calls Qt's 'void QQmlListReferencePrivate::addref()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmllistreferenceprivate.html#addref
    """
    #  void QQmlListReferencePrivate::addref()
    self.uglySide.call('ritual_ZN24QQmlListReferencePrivate6addrefEv')

  def release(self) -> None:
    """
    Calls Qt's 'void QQmlListReferencePrivate::release()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmllistreferenceprivate.html#release
    """
    #  void QQmlListReferencePrivate::release()
    self.uglySide.call('ritual_ZN24QQmlListReferencePrivate7releaseEv')

  def elementType(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQmlListReferencePrivate::elementType()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmllistreferenceprivate.html#elementType

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQmlListReferencePrivate::elementType()
    address = self.uglySide.call(
        'ritual_ZN24QQmlListReferencePrivate11elementTypeEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @staticmethod
  def init(*__, **_) -> Never:
    """
    Qt's 'QQmlListReference QQmlListReferencePrivate::init(const
    QQmlListProperty<QObject> &a0, QMetaType a1)': names
    'QQmlListProperty<QObject>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlListReferencePrivate.init' has no cute function yet. Qt's "
        "'QQmlListReference QQmlListReferencePrivate::init(const "
        "QQmlListProperty<QObject> &a0, QMetaType a1)': names "
        "'QQmlListProperty<QObject>', which has no cute class yet.")
