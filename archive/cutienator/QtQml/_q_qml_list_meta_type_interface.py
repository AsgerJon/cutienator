"""
QQmlListMetaTypeInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlmetatype_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlListMetaTypeInterface to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlListMetaTypeInterface(QtPrivate.QMetaTypeInterface):
  """
  The cute side of Qt's QQmlListMetaTypeInterface: a plain Python object
  standing in front of one C++ QQmlListMetaTypeInterface.

  It is built on the cute 'QtPrivate::QMetaTypeInterface', as Qt's
  QQmlListMetaTypeInterface is built on Qt's QtPrivate::QMetaTypeInterface,
  and has everything that class has.

  What exists
  -----------

  No function of Qt's QQmlListMetaTypeInterface yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlListMetaTypeInterface that Python can read are attributes, 2 in all:
  'name', 'valueType'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlListMetaTypeInterface is created at the first use, not by
    'QQmlListMetaTypeInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlListMetaTypeInterface.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlListMetaTypeInterface'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlListMetaTypeInterface, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  name = Field()
  valueType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QQmlListMetaTypeInterface::name' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlListMetaTypeInterface. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QQmlListMetaTypeInterface::name
    address = self.uglySide.call(
        'ritual_get_25QQmlListMetaTypeInterface4name',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @valueType.GET
  def _getValueType(self) -> Optional[QtPrivate.QMetaTypeInterface]:
    """
    Reads Qt's data member 'const QtPrivate::QMetaTypeInterface *
    QQmlListMetaTypeInterface::valueType'.
    """
    #  reads the data member const QtPrivate::QMetaTypeInterface *
    #      QQmlListMetaTypeInterface::valueType
    address = self.uglySide.call(
        'ritual_get_25QQmlListMetaTypeInterface9valueType',
    )
    return QtPrivate.QMetaTypeInterface._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QQmlListMetaTypeInterface::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('name', value, QByteArray)
    #  writes the data member QByteArray QQmlListMetaTypeInterface::name
    self.uglySide.call(
        'ritual_set_25QQmlListMetaTypeInterface4name', self._valueOf(value),
    )

  @valueType.SET
  def _setValueType(self, value: QtPrivate.QMetaTypeInterface) -> None:
    """
    Writes Qt's data member 'const QtPrivate::QMetaTypeInterface *
    QQmlListMetaTypeInterface::valueType'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QtPrivate.QMetaTypeInterface, NoneType)):
      raise TypeException(
          'valueType', value, QtPrivate.QMetaTypeInterface, NoneType)
    #  writes the data member const QtPrivate::QMetaTypeInterface *
    #      QQmlListMetaTypeInterface::valueType
    self.uglySide.call(
        'ritual_set_25QQmlListMetaTypeInterface9valueType',
        self._addressOf(value),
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

  @overload(QByteArray, QtPrivate.QMetaTypeInterface)
  @overload(QByteArray, NoneType)
  def __init__(
      self,
      name: QByteArray,
      valueType: Optional[QtPrivate.QMetaTypeInterface],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlListMetaTypeInterface::QQmlListMetaTypeInterface(QByteArray name,
    const QtPrivate::QMetaTypeInterface *valueType)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmllistmetatypeinterface.html

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    valueType : Optional[QtPrivate.QMetaTypeInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlListMetaTypeInterface::QQmlListMetaTypeInterface(QByteArray name,
    #      const QtPrivate::QMetaTypeInterface *valueType)
    self._noteCreation(QQmlListMetaTypeInterface, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN25QQmlListMetaTypeInterfaceC1E10QByteArrayPKN9QtPrivate18'
        'QMetaTypeInterfaceE',
        self._valueOf(name), self._addressOf(valueType),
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
