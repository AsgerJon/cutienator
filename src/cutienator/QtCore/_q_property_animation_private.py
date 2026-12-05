"""
QPropertyAnimationPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qpropertyanimation_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QPropertyAnimationPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QVariantAnimationPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QByteArray, QObject, QPropertyAnimation, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QObject = WAIT['QObject']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPropertyAnimationPrivate(QVariantAnimationPrivate):
  """
  The cute side of Qt's QPropertyAnimationPrivate: a plain Python object
  standing in front of one C++ QPropertyAnimationPrivate.

  It is built on the cute 'QVariantAnimationPrivate', as Qt's
  QPropertyAnimationPrivate is built on Qt's QVariantAnimationPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QPropertyAnimationPrivate that has a ritual and that
  Python can call so far, 8 names in all: 'q_func',
  'setTargetObjectForwarder', '_qt_property_targetObject_offset',
  'targetObjectDestroyed', 'setPropertyName',
  '_qt_property_propertyName_offset', 'updateProperty', 'updateMetaProperty'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QPropertyAnimationPrivate that Python can read are attributes, 2 in
  all: 'propertyType', 'propertyIndex'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QPropertyAnimation *QPropertyAnimationPrivate::q_func()
    const': takes in Python what 'QPropertyAnimation
    *QPropertyAnimationPrivate::q_func()' takes.
  - Qt's 'QPropertyAnimationPrivate::~QPropertyAnimationPrivate()': the
    destructor: Python never removes a C++ QPropertyAnimationPrivate.

  What to expect
  --------------

  - The C++ QPropertyAnimationPrivate is created at the first use, not by
    'QPropertyAnimationPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPropertyAnimationPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _qt_property_targetObject_offset() -> int:
    """
    Calls Qt's 'size_t
    QPropertyAnimationPrivate::_qt_property_targetObject_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyanimationprivate.html
    """
    #  size_t QPropertyAnimationPrivate::_qt_property_targetObject_offset()
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN25QPropertyAnimationPrivate32_qt_property_targetObject_of'
        'fsetEv',
    )

  @staticmethod
  def _qt_property_propertyName_offset() -> int:
    """
    Calls Qt's 'size_t
    QPropertyAnimationPrivate::_qt_property_propertyName_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyanimationprivate.html
    """
    #  size_t QPropertyAnimationPrivate::_qt_property_propertyName_offset()
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN25QPropertyAnimationPrivate32_qt_property_propertyName_of'
        'fsetEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPropertyAnimationPrivate'

  #  A C++ QPropertyAnimationPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPropertyAnimationPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPropertyAnimationPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  propertyType = Field()
  propertyIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @propertyType.GET
  def _getPropertyType(self) -> int:
    """
    Reads Qt's data member 'int QPropertyAnimationPrivate::propertyType'.
    """
    #  reads the data member int QPropertyAnimationPrivate::propertyType
    return self.uglySide.call(
        'ritual_get_25QPropertyAnimationPrivate12propertyType',
    )

  @propertyIndex.GET
  def _getPropertyIndex(self) -> int:
    """
    Reads Qt's data member 'int QPropertyAnimationPrivate::propertyIndex'.
    """
    #  reads the data member int QPropertyAnimationPrivate::propertyIndex
    return self.uglySide.call(
        'ritual_get_25QPropertyAnimationPrivate13propertyIndex',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @propertyType.SET
  def _setPropertyType(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPropertyAnimationPrivate::propertyType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('propertyType', value, int)
    #  writes the data member int QPropertyAnimationPrivate::propertyType
    self.uglySide.call(
        'ritual_set_25QPropertyAnimationPrivate12propertyType', value,
    )

  @propertyIndex.SET
  def _setPropertyIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPropertyAnimationPrivate::propertyIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('propertyIndex', value, int)
    #  writes the data member int QPropertyAnimationPrivate::propertyIndex
    self.uglySide.call(
        'ritual_set_25QPropertyAnimationPrivate13propertyIndex', value,
    )

  @overload(QObject)
  @overload(NoneType)
  def setTargetObjectForwarder(self, target: Optional[QObject]) -> None:
    """
    Calls Qt's 'void
    QPropertyAnimationPrivate::setTargetObjectForwarder(QObject *target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyanimationprivate.html

    Parameters
    ----------

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPropertyAnimationPrivate::setTargetObjectForwarder(QObject
    #      *target)
    self.uglySide.call(
        'ritual_ZN25QPropertyAnimationPrivate24setTargetObjectForwarderEP7Q'
        'Object',
        self._addressOf(target, 'QObject'),
    )

  @overload(QByteArray)
  def setPropertyName(self, propertyName: QByteArray) -> None:
    """
    Calls Qt's 'void QPropertyAnimationPrivate::setPropertyName(const
    QByteArray &propertyName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyanimationprivate.html#setPropertyName

    Parameters
    ----------

    propertyName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QPropertyAnimationPrivate::setPropertyName(const QByteArray
    #      &propertyName)
    self.uglySide.call(
        'ritual_ZN25QPropertyAnimationPrivate15setPropertyNameERK10QByteArr'
        'ay',
        self._valueOf(propertyName),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPropertyAnimationPrivate::QPropertyAnimationPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyanimationprivate.html
    """
    #  QPropertyAnimationPrivate::QPropertyAnimationPrivate()
    self._noteCreation(QPropertyAnimationPrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN25QPropertyAnimationPrivateC1Ev',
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

  def q_func(self) -> Optional[QPropertyAnimation]:
    """
    Calls Qt's 'QPropertyAnimation *QPropertyAnimationPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyanimationprivate.html#q_func

    Returns
    -------

    Optional[QPropertyAnimation]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPropertyAnimation *QPropertyAnimationPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN25QPropertyAnimationPrivate6q_funcEv',
    )
    from . import QPropertyAnimation
    return QPropertyAnimation._cuteAt(address)

  def targetObjectDestroyed(self) -> None:
    """
    Calls Qt's 'void QPropertyAnimationPrivate::targetObjectDestroyed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyanimationprivate.html
    """
    #  void QPropertyAnimationPrivate::targetObjectDestroyed()
    self.uglySide.call(
        'ritual_ZN25QPropertyAnimationPrivate21targetObjectDestroyedEv',
    )

  @overload(QVariant)
  def updateProperty(self, newValue: QVariant) -> None:
    """
    Calls Qt's 'void QPropertyAnimationPrivate::updateProperty(const QVariant
    &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyanimationprivate.html#updateProperty

    Parameters
    ----------

    newValue : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QPropertyAnimationPrivate::updateProperty(const QVariant &a0)
    self.uglySide.call(
        'ritual_ZN25QPropertyAnimationPrivate14updatePropertyERK8QVariant',
        self._valueOf(newValue),
    )

  def updateMetaProperty(self) -> None:
    """
    Calls Qt's 'void QPropertyAnimationPrivate::updateMetaProperty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyanimationprivate.html#updateMetaProperty
    """
    #  void QPropertyAnimationPrivate::updateMetaProperty()
    self.uglySide.call(
        'ritual_ZN25QPropertyAnimationPrivate18updateMetaPropertyEv',
    )
