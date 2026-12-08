"""
QStylePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qstyle_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QStylePrivate to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QStyle
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QStyle = WAIT['QStyle']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QStylePrivate(QObjectPrivate):
  """
  The cute side of Qt's QStylePrivate: a plain Python object standing in
  front of one C++ QStylePrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QStylePrivate is built on
  Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QStylePrivate that has a ritual and that Python can
  call so far, 3 names in all: 'q_func', 'get', 'useFullScreenForPopup'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QStylePrivate that Python can read are attributes, 2 in all: 'proxyStyle',
  'name'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QStyle *QStylePrivate::q_func() const': takes in Python what
    'QStyle *QStylePrivate::q_func()' takes.
  - Qt's 'const QStylePrivate *QStylePrivate::get(const QStyle *s)': takes in
    Python what 'QStylePrivate *QStylePrivate::get(QStyle *s)' takes.

  What to expect
  --------------

  - The C++ QStylePrivate is created at the first use, not by
    'QStylePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QStylePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QStyle)
  @overload(NoneType)
  def get(s: Optional[QStyle]) -> Optional[QStylePrivate]:
    """
    Calls Qt's 'QStylePrivate *QStylePrivate::get(QStyle *s)'.

    Qt's own words: https://doc.qt.io/qt-6/qstyleprivate.html#get

    Parameters
    ----------

    s : Optional[QStyle]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QStylePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QStylePrivate *QStylePrivate::get(QStyle *s)
    address = Rituals.callFrom(
        'QtWidgets', 'ritual_ZN13QStylePrivate3getEP6QStyle',
        CuteMixin._addressOf(s),
    )
    return QStylePrivate._cuteAt(address)

  @staticmethod
  def useFullScreenForPopup() -> bool:
    """
    Calls Qt's 'bool QStylePrivate::useFullScreenForPopup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleprivate.html#useFullScreenForPopup
    """
    #  bool QStylePrivate::useFullScreenForPopup()
    return Rituals.callFrom(
        'QtWidgets', 'ritual_ZN13QStylePrivate21useFullScreenForPopupEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStylePrivate'

  #  A C++ QStylePrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QStylePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStylePrivate, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  proxyStyle = Field()
  name = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @proxyStyle.GET
  def _getProxyStyle(self) -> Optional[QStyle]:
    """
    Reads Qt's data member 'QStyle * QStylePrivate::proxyStyle'.
    """
    #  reads the data member QStyle * QStylePrivate::proxyStyle
    address = self.uglySide.call('ritual_get_13QStylePrivate10proxyStyle')
    from . import QStyle
    return QStyle._cuteAt(address)

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QStylePrivate::name'.
    """
    #  reads the data member QString QStylePrivate::name
    return self.uglySide.call('ritual_get_13QStylePrivate4name')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @proxyStyle.SET
  def _setProxyStyle(self, value: QStyle) -> None:
    """
    Writes Qt's data member 'QStyle * QStylePrivate::proxyStyle'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QStyle
    if not isinstance(value, (QStyle, NoneType)):
      raise TypeException('proxyStyle', value, QStyle, NoneType)
    #  writes the data member QStyle * QStylePrivate::proxyStyle
    self.uglySide.call(
        'ritual_set_13QStylePrivate10proxyStyle', self._addressOf(value),
    )

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QStylePrivate::name'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QStylePrivate::name
    self.uglySide.call('ritual_set_13QStylePrivate4name', value)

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
    Notes what was given, for Qt's 'QStylePrivate::QStylePrivate()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qstyleprivate.html#QStylePrivate
    """
    #  QStylePrivate::QStylePrivate()
    self._noteCreation(QStylePrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN13QStylePrivateC1Ev',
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

  def q_func(self) -> Optional[QStyle]:
    """
    Calls Qt's 'QStyle *QStylePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qstyleprivate.html#q_func

    Returns
    -------

    Optional[QStyle]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QStyle *QStylePrivate::q_func()
    address = self.uglySide.call('ritual_ZN13QStylePrivate6q_funcEv')
    from . import QStyle
    return QStyle._cuteAt(address)
