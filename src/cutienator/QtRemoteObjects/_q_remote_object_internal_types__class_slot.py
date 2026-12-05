"""
QRemoteObjectInternalTypes::ClassSlot binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectstructs_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QRemoteObjectInternalTypes::ClassSlot to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class ClassSlot(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRemoteObjectInternalTypes::ClassSlot: a plain Python
  object standing in front of one C++ QRemoteObjectInternalTypes::ClassSlot.

  C++ hands a QRemoteObjectInternalTypes::ClassSlot around as a copy, so
  every C++ QRemoteObjectInternalTypes::ClassSlot behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QRemoteObjectInternalTypes::ClassSlot yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QRemoteObjectInternalTypes::ClassSlot that Python can read are attributes,
  3 in all: 'signature', 'returnType', 'parameterNames'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRemoteObjectInternalTypes::ClassSlot::~ClassSlot()': the
    destructor: Python removes its C++ QRemoteObjectInternalTypes::ClassSlot
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QRemoteObjectInternalTypes::ClassSlot is created at the first
    use, not by 'QRemoteObjectInternalTypes::ClassSlot(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRemoteObjectInternalTypes::ClassSlot back gives a
    copy the ritual made for Python, in a new cute
    QRemoteObjectInternalTypes::ClassSlot.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRemoteObjectInternalTypes::ClassSlot'

  #  Qt's '~QRemoteObjectInternalTypes::ClassSlot()'. Naming it makes this a
  #  value class: Python owns every C++ QRemoteObjectInternalTypes::ClassSlot
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QRemoteObjectInternalTypes9ClassSlotD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRemoteObjectInternalTypes::ClassSlot, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  signature = Field()
  returnType = Field()
  parameterNames = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @signature.GET
  def _getSignature(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QRemoteObjectInternalTypes::ClassSlot::signature' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QRemoteObjectInternalTypes::ClassSlot. It keeps this object alive while
    it is held.
    """
    #  reads the data member QByteArray
    #      QRemoteObjectInternalTypes::ClassSlot::signature
    address = self.uglySide.call(
        'ritual_get_26QRemoteObjectInternalTypes9ClassSlot9signature',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @returnType.GET
  def _getReturnType(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QRemoteObjectInternalTypes::ClassSlot::returnType' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QRemoteObjectInternalTypes::ClassSlot. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray
    #      QRemoteObjectInternalTypes::ClassSlot::returnType
    address = self.uglySide.call(
        'ritual_get_26QRemoteObjectInternalTypes9ClassSlot10returnType',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @parameterNames.GET
  def _getParameterNames(self) -> QList[QByteArray]:
    """
    Reads Qt's data member 'QByteArrayList
    QRemoteObjectInternalTypes::ClassSlot::parameterNames' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QRemoteObjectInternalTypes::ClassSlot. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArrayList
    #      QRemoteObjectInternalTypes::ClassSlot::parameterNames
    address = self.uglySide.call(
        'ritual_get_26QRemoteObjectInternalTypes9ClassSlot14parameterNames',
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @signature.SET
  def _setSignature(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QRemoteObjectInternalTypes::ClassSlot::signature'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('signature', value, QByteArray)
    #  writes the data member QByteArray
    #      QRemoteObjectInternalTypes::ClassSlot::signature
    self.uglySide.call(
        'ritual_set_26QRemoteObjectInternalTypes9ClassSlot9signature',
        self._valueOf(value),
    )

  @returnType.SET
  def _setReturnType(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QRemoteObjectInternalTypes::ClassSlot::returnType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('returnType', value, QByteArray)
    #  writes the data member QByteArray
    #      QRemoteObjectInternalTypes::ClassSlot::returnType
    self.uglySide.call(
        'ritual_set_26QRemoteObjectInternalTypes9ClassSlot10returnType',
        self._valueOf(value),
    )

  @parameterNames.SET
  def _setParameterNames(self, value: QList[QByteArray]) -> None:
    """
    Writes Qt's data member 'QByteArrayList
    QRemoteObjectInternalTypes::ClassSlot::parameterNames'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QList[QByteArray](value)
    if not isinstance(value, QList[QByteArray]):
      raise TypeException('parameterNames', value, QList[QByteArray])
    #  writes the data member QByteArrayList
    #      QRemoteObjectInternalTypes::ClassSlot::parameterNames
    self.uglySide.call(
        'ritual_set_26QRemoteObjectInternalTypes9ClassSlot14parameterNames',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ClassSlot:
    """
    Gives a new QRemoteObjectInternalTypes::ClassSlot made by Qt's copy
    constructor: a C++ QRemoteObjectInternalTypes::ClassSlot of its own,
    which Python owns, holding what this one holds.
    """
    return ClassSlot(self)

  def __deepcopy__(self, memo: dict) -> ClassSlot:
    """As '__copy__': C++ copies a QRemoteObjectInternalTypes::ClassSlot whole."""
    return ClassSlot(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRemoteObjectInternalTypes::ClassSlot::ClassSlot()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectinternaltypes-classslot.html
    """
    #  QRemoteObjectInternalTypes::ClassSlot::ClassSlot()
    self._noteCreation(ClassSlot, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN26QRemoteObjectInternalTypes9ClassSlotC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ClassSlot) -> None:
    """
    Notes what was given, for Qt's
    'QRemoteObjectInternalTypes::ClassSlot::ClassSlot(const
    QRemoteObjectInternalTypes::ClassSlot &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectinternaltypes-classslot.html

    Parameters
    ----------

    other : ClassSlot
      Passed on as a value: Qt reads the C++
      QRemoteObjectInternalTypes::ClassSlot, which stays Python's own.
    """
    #  QRemoteObjectInternalTypes::ClassSlot::ClassSlot(const
    #      QRemoteObjectInternalTypes::ClassSlot &other)
    self._noteCreation(ClassSlot, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN26QRemoteObjectInternalTypes9ClassSlotC1ERKS0_',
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


#  Qt's 'QList<QRemoteObjectInternalTypes::ClassSlot>': the list of
#  QRemoteObjectInternalTypes::ClassSlot, which 'QList[ClassSlot]' gives. It
#  is made here, so that there is one as soon as there can be a
#  QRemoteObjectInternalTypes::ClassSlot.
QList.createSpecialization(
    ClassSlot, 'value',
    make='ritual_list_make_QRemoteObjectInternalTypes__ClassSlot',
    add='ritual_list_add_QRemoteObjectInternalTypes__ClassSlot',
    size='ritual_list_size_QRemoteObjectInternalTypes__ClassSlot',
    at='ritual_list_at_QRemoteObjectInternalTypes__ClassSlot',
    drop='ritual_list_drop_QRemoteObjectInternalTypes__ClassSlot',
)
