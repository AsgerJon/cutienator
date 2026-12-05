"""
QQmlMetaTypeInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlmetatype_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlMetaTypeInterface to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QQmlMetaTypeInterface(QtPrivate.QMetaTypeInterface):
  """
  The cute side of Qt's QQmlMetaTypeInterface: a plain Python object standing
  in front of one C++ QQmlMetaTypeInterface.

  It is built on the cute 'QtPrivate::QMetaTypeInterface', as Qt's
  QQmlMetaTypeInterface is built on Qt's QtPrivate::QMetaTypeInterface, and
  has everything that class has.

  What exists
  -----------

  No function of Qt's QQmlMetaTypeInterface yet. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QQmlMetaTypeInterface
  that Python can read are attributes, 1 in all: 'name'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlMetaTypeInterface is created at the first use, not by
    'QQmlMetaTypeInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlMetaTypeInterface.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlMetaTypeInterface'

  #  What C++ makes a QQmlMetaTypeInterface of, unasked, where a
  #  QQmlMetaTypeInterface is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQmlMetaTypeInterface is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QByteArray',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlMetaTypeInterface, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  name = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QQmlMetaTypeInterface::name' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQmlMetaTypeInterface. It keeps this object alive while it
    is held.
    """
    #  reads the data member QByteArray QQmlMetaTypeInterface::name
    address = self.uglySide.call('ritual_get_21QQmlMetaTypeInterface4name')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QQmlMetaTypeInterface::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('name', value, QByteArray)
    #  writes the data member QByteArray QQmlMetaTypeInterface::name
    self.uglySide.call(
        'ritual_set_21QQmlMetaTypeInterface4name', self._valueOf(value),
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

  @overload(QByteArray)
  def __init__(self, name: QByteArray) -> None:
    """
    Notes what was given, for Qt's
    'QQmlMetaTypeInterface::QQmlMetaTypeInterface(QByteArray name)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlmetatypeinterface.html#QQmlMetaTypeInterface

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  QQmlMetaTypeInterface::QQmlMetaTypeInterface(QByteArray name)
    self._noteCreation(QQmlMetaTypeInterface, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN21QQmlMetaTypeInterfaceC1E10QByteArray',
        self._valueOf(name),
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
