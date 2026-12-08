"""
QQC2::QStylePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyle_p_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QStylePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate
from . import QQC2

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QStylePrivate(QObjectPrivate):
  """
  The cute side of Qt's QQC2::QStylePrivate: a plain Python object standing
  in front of one C++ QQC2::QStylePrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QQC2::QStylePrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQC2::QStylePrivate that has a ritual and that
  Python can call so far, 2 names in all: 'q_func', 'useFullScreenForPopup'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QQC2::QStylePrivate that Python can read are attributes, 2 in all:
  'layoutSpacingIndex', 'proxyStyle'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QStyle *QQC2::QStylePrivate::q_func() const': takes in Python
    what 'QStyle *QQC2::QStylePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQC2::QStylePrivate is created at the first use, not by
    'QQC2::QStylePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQC2::QStylePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def useFullScreenForPopup() -> bool:
    """
    Calls Qt's 'bool QQC2::QStylePrivate::useFullScreenForPopup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleprivate.html#useFullScreenForPopup
    """
    #  bool QQC2::QStylePrivate::useFullScreenForPopup()
    return Rituals.callFrom(
        'QtQuickNativeStyle',
        'ritual_ZN4QQC213QStylePrivate21useFullScreenForPopupEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQC2::QStylePrivate'

  #  A C++ QQC2::QStylePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQC2_QStylePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QStylePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  layoutSpacingIndex = Field()
  proxyStyle = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @layoutSpacingIndex.GET
  def _getLayoutSpacingIndex(self) -> int:
    """
    Reads Qt's data member 'int QQC2::QStylePrivate::layoutSpacingIndex'.
    """
    #  reads the data member int QQC2::QStylePrivate::layoutSpacingIndex
    return self.uglySide.call(
        'ritual_get_4QQC213QStylePrivate18layoutSpacingIndex',
    )

  @proxyStyle.GET
  def _getProxyStyle(self) -> Optional[QQC2.QStyle]:
    """
    Reads Qt's data member 'QQC2::QStyle * QQC2::QStylePrivate::proxyStyle'.
    """
    #  reads the data member QStyle * QQC2::QStylePrivate::proxyStyle
    address = self.uglySide.call(
        'ritual_get_4QQC213QStylePrivate10proxyStyle',
    )
    return QQC2.QStyle._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @layoutSpacingIndex.SET
  def _setLayoutSpacingIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQC2::QStylePrivate::layoutSpacingIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('layoutSpacingIndex', value, int)
    #  writes the data member int QQC2::QStylePrivate::layoutSpacingIndex
    self.uglySide.call(
        'ritual_set_4QQC213QStylePrivate18layoutSpacingIndex', value,
    )

  @proxyStyle.SET
  def _setProxyStyle(self, value: QQC2.QStyle) -> None:
    """
    Writes Qt's data member 'QQC2::QStyle * QQC2::QStylePrivate::proxyStyle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQC2.QStyle, NoneType)):
      raise TypeException('proxyStyle', value, QQC2.QStyle, NoneType)
    #  writes the data member QStyle * QQC2::QStylePrivate::proxyStyle
    self.uglySide.call(
        'ritual_set_4QQC213QStylePrivate10proxyStyle',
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQC2::QStylePrivate::QStylePrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleprivate.html#QStylePrivate
    """
    #  QQC2::QStylePrivate::QStylePrivate()
    self._noteCreation(QStylePrivate, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC213QStylePrivateC1Ev',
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

  def q_func(self) -> Optional[QQC2.QStyle]:
    """
    Calls Qt's 'QStyle *QQC2::QStylePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qqc2-qstyleprivate.html#q_func

    Returns
    -------

    Optional[QQC2.QStyle]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QStyle *QQC2::QStylePrivate::q_func()
    address = self.uglySide.call('ritual_ZN4QQC213QStylePrivate6q_funcEv')
    return QQC2.QStyle._cuteAt(address)
