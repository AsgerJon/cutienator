"""
QRemoteObjectPackets::QRO_ binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectpacket_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QRemoteObjectPackets::QRO_ to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QRemoteObjectPackets

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QVariant
  from . import QRemoteObjectSourceBase
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRemoteObjectSourceBase = WAIT['QRemoteObjectSourceBase']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRO_(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRemoteObjectPackets::QRO_: a plain Python object
  standing in front of one C++ QRemoteObjectPackets::QRO_.

  C++ hands a QRemoteObjectPackets::QRO_ around as a copy, so every C++
  QRemoteObjectPackets::QRO_ behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QRemoteObjectPackets::QRO_ yet. It can be made from
  Python, in 4 ways; see '__init__'. The data members of Qt's
  QRemoteObjectPackets::QRO_ that Python can read are attributes, 6 in all:
  'name', 'typeName', 'type', 'isNull', 'classDefinition', 'parameters'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRemoteObjectPackets::QRO_::~QRO_()': the destructor: Python
    removes its C++ QRemoteObjectPackets::QRO_ by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QRemoteObjectPackets::QRO_ is created at the first use, not by
    'QRemoteObjectPackets::QRO_(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRemoteObjectPackets::QRO_ back gives a copy the
    ritual made for Python, in a new cute QRemoteObjectPackets::QRO_.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRemoteObjectPackets::QRO_'

  #  Qt's '~QRemoteObjectPackets::QRO_()'. Naming it makes this a value
  #  class: Python owns every C++ QRemoteObjectPackets::QRO_ behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QRemoteObjectPackets4QRO_D1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRemoteObjectPackets::QRO_, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  name = Field()
  typeName = Field()
  type = Field()
  isNull = Field()
  classDefinition = Field()
  parameters = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QRemoteObjectPackets::QRO_::name'.
    """
    #  reads the data member QString QRemoteObjectPackets::QRO_::name
    return self.uglySide.call('ritual_get_20QRemoteObjectPackets4QRO_4name')

  @typeName.GET
  def _getTypeName(self) -> str:
    """
    Reads Qt's data member 'QString QRemoteObjectPackets::QRO_::typeName'.
    """
    #  reads the data member QString QRemoteObjectPackets::QRO_::typeName
    return self.uglySide.call(
        'ritual_get_20QRemoteObjectPackets4QRO_8typeName',
    )

  @type.GET
  def _getType(self) -> QRemoteObjectPackets.ObjectType:
    """
    Reads Qt's data member 'QRemoteObjectPackets::ObjectType
    QRemoteObjectPackets::QRO_::type'.
    """
    #  reads the data member ObjectType QRemoteObjectPackets::QRO_::type
    return QRemoteObjectPackets.ObjectType(self.uglySide.call(
        'ritual_get_20QRemoteObjectPackets4QRO_4type',
    ))

  @isNull.GET
  def _getIsNull(self) -> bool:
    """
    Reads Qt's data member 'bool QRemoteObjectPackets::QRO_::isNull'.
    """
    #  reads the data member bool QRemoteObjectPackets::QRO_::isNull
    return self.uglySide.call(
        'ritual_get_20QRemoteObjectPackets4QRO_6isNull',
    )

  @classDefinition.GET
  def _getClassDefinition(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QRemoteObjectPackets::QRO_::classDefinition' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QRemoteObjectPackets::QRO_. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QRemoteObjectPackets::QRO_::classDefinition
    address = self.uglySide.call(
        'ritual_get_20QRemoteObjectPackets4QRO_15classDefinition',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @parameters.GET
  def _getParameters(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QRemoteObjectPackets::QRO_::parameters' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QRemoteObjectPackets::QRO_. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QRemoteObjectPackets::QRO_::parameters
    address = self.uglySide.call(
        'ritual_get_20QRemoteObjectPackets4QRO_10parameters',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QRemoteObjectPackets::QRO_::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QRemoteObjectPackets::QRO_::name
    self.uglySide.call('ritual_set_20QRemoteObjectPackets4QRO_4name', value)

  @typeName.SET
  def _setTypeName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QRemoteObjectPackets::QRO_::typeName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('typeName', value, str)
    #  writes the data member QString QRemoteObjectPackets::QRO_::typeName
    self.uglySide.call(
        'ritual_set_20QRemoteObjectPackets4QRO_8typeName', value,
    )

  @type.SET
  def _setType(self, value: QRemoteObjectPackets.ObjectType) -> None:
    """
    Writes Qt's data member 'QRemoteObjectPackets::ObjectType
    QRemoteObjectPackets::QRO_::type'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QRemoteObjectPackets.ObjectType):
      raise TypeException('type', value, QRemoteObjectPackets.ObjectType)
    #  writes the data member ObjectType QRemoteObjectPackets::QRO_::type
    self.uglySide.call(
        'ritual_set_20QRemoteObjectPackets4QRO_4type', value.value,
    )

  @isNull.SET
  def _setIsNull(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QRemoteObjectPackets::QRO_::isNull'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isNull', value, bool)
    #  writes the data member bool QRemoteObjectPackets::QRO_::isNull
    self.uglySide.call(
        'ritual_set_20QRemoteObjectPackets4QRO_6isNull', value,
    )

  @classDefinition.SET
  def _setClassDefinition(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QRemoteObjectPackets::QRO_::classDefinition'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('classDefinition', value, QByteArray)
    #  writes the data member QByteArray
    #      QRemoteObjectPackets::QRO_::classDefinition
    self.uglySide.call(
        'ritual_set_20QRemoteObjectPackets4QRO_15classDefinition',
        self._valueOf(value),
    )

  @parameters.SET
  def _setParameters(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QRemoteObjectPackets::QRO_::parameters'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('parameters', value, QByteArray)
    #  writes the data member QByteArray
    #      QRemoteObjectPackets::QRO_::parameters
    self.uglySide.call(
        'ritual_set_20QRemoteObjectPackets4QRO_10parameters',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRO_:
    """
    Gives a new QRemoteObjectPackets::QRO_ made by Qt's copy constructor: a
    C++ QRemoteObjectPackets::QRO_ of its own, which Python owns, holding
    what this one holds.
    """
    return QRO_(self)

  def __deepcopy__(self, memo: dict) -> QRO_:
    """As '__copy__': C++ copies a QRemoteObjectPackets::QRO_ whole."""
    return QRO_(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QRemoteObjectPackets::QRO_::QRO_()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-qro_.html#QRO_
    """
    #  QRemoteObjectPackets::QRO_::QRO_()
    self._noteCreation(QRO_, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN20QRemoteObjectPackets4QRO_C1Ev',
    ))

  @overload(QRemoteObjectSourceBase)
  @overload(NoneType)
  def __init__(self, source: Optional[QRemoteObjectSourceBase]) -> None:
    """
    Notes what was given, for Qt's
    'QRemoteObjectPackets::QRO_::QRO_(QRemoteObjectSourceBase *source)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-qro_.html#QRO_

    Parameters
    ----------

    source : Optional[QRemoteObjectSourceBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QRemoteObjectPackets::QRO_::QRO_(QRemoteObjectSourceBase *source)
    self._noteCreation(QRO_, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN20QRemoteObjectPackets4QRO_C1EP23QRemoteObjectSourceBase',
        self._addressOf(source),
    ))

  @overload(QVariant)
  def __init__(self, value: QVariant) -> None:
    """
    Notes what was given, for Qt's 'QRemoteObjectPackets::QRO_::QRO_(const
    QVariant &value)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-qro_.html#QRO_

    Parameters
    ----------

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  QRemoteObjectPackets::QRO_::QRO_(const QVariant &value)
    self._noteCreation(QRO_, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN20QRemoteObjectPackets4QRO_C1ERK8QVariant',
        self._valueOf(value),
    ))

  @overload(THIS)
  def __init__(self, other: QRO_) -> None:
    """
    Notes what was given, for Qt's 'QRemoteObjectPackets::QRO_::QRO_(const
    QRemoteObjectPackets::QRO_ &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-qro_.html#QRO_

    Parameters
    ----------

    other : QRO_
      Passed on as a value: Qt reads the C++ QRemoteObjectPackets::QRO_,
      which stays Python's own.
    """
    #  QRemoteObjectPackets::QRO_::QRO_(const QRemoteObjectPackets::QRO_
    #      &other)
    self._noteCreation(QRO_, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN20QRemoteObjectPackets4QRO_C1ERKS0_',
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
