"""
QCClip binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterengineutils_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCClip to be private: it declares the class in a header it calls
#  private. cutienator does not care. Qt hands objects of the class out all
#  the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QCClip(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCClip: a plain Python object standing in front of
  one C++ QCClip.

  C++ hands a QCClip around as a copy, so every C++ QCClip behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QCClip yet. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QCClip that Python can read are
  attributes, 2 in all: 'transform', 'rect'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCClip::~QCClip()': the destructor: Python removes its C++ QCClip
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCClip is created at the first use, not by 'QCClip(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCClip back gives a copy the ritual made for Python,
    in a new cute QCClip.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCClip'

  #  Qt's '~QCClip()'. Naming it makes this a value class: Python owns every
  #  C++ QCClip behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN6QCClipD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCClip, each read and written by rituals of its
  #  own. A member that is a value of a class is read in place: what reading
  #  it gives stands for the member itself, so a change made through it
  #  changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  transform = Field()
  rect = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @transform.GET
  def _getTransform(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform QCClip::transform' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QCClip. It keeps this object alive while it is held.
    """
    #  reads the data member QTransform QCClip::transform
    address = self.uglySide.call('ritual_get_6QCClip9transform')
    from ..QtGui import QTransform
    return QTransform._cuteInside(address, self)

  @rect.GET
  def _getRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QCClip::rect' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QCClip. It keeps this object alive while it is held.
    """
    #  reads the data member QRectF QCClip::rect
    address = self.uglySide.call('ritual_get_6QCClip4rect')
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @transform.SET
  def _setTransform(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform QCClip::transform'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('transform', value, QTransform)
    #  writes the data member QTransform QCClip::transform
    self.uglySide.call('ritual_set_6QCClip9transform', self._valueOf(value))

  @rect.SET
  def _setRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QCClip::rect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('rect', value, QRectF)
    #  writes the data member QRectF QCClip::rect
    self.uglySide.call('ritual_set_6QCClip4rect', self._valueOf(value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCClip:
    """
    Gives a new QCClip made by Qt's copy constructor: a C++ QCClip of its
    own, which Python owns, holding what this one holds.
    """
    return QCClip(self)

  def __deepcopy__(self, memo: dict) -> QCClip:
    """As '__copy__': C++ copies a QCClip whole."""
    return QCClip(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCClip::QCClip()', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qcclip.html#QCClip
    """
    #  QCClip::QCClip()
    self._noteCreation(QCClip, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN6QCClipC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCClip) -> None:
    """
    Notes what was given, for Qt's 'QCClip::QCClip(const QCClip &other)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcclip.html#QCClip

    Parameters
    ----------

    other : QCClip
      Passed on as a value: Qt reads the C++ QCClip, which stays Python's
      own.
    """
    #  QCClip::QCClip(const QCClip &other)
    self._noteCreation(QCClip, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN6QCClipC1ERKS_', self._valueOf(other),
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
