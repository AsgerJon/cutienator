"""
QTextInlineObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qtextlayout.h, Qt 6.12.0. Changes made here are lost, save
#  '_refuseInvalid', 'rect', 'width', 'ascent', 'descent', 'height',
#  'textDirection', 'textPosition', 'formatIndex', 'format', 'setWidth',
#  'setAscent', 'setDescent', written by hand on 2026-12-22, and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QRectF
  from . import QTextFormat


class QTextInlineObject(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextInlineObject: a plain Python object standing in
  front of one C++ QTextInlineObject.

  C++ hands a QTextInlineObject around as a copy, so every C++
  QTextInlineObject behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextInlineObject that has a ritual and that Python
  can call so far, 13 names in all: 'isValid', 'rect', 'width', 'ascent',
  'descent', 'height', 'textDirection', 'setWidth', 'setAscent',
  'setDescent', 'textPosition', 'formatIndex', 'format'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextInlineObject::~QTextInlineObject()': the destructor: Python
    removes its C++ QTextInlineObject by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 17 functions Qt declares: 1 not a gap.

  What to expect
  --------------

  - The C++ QTextInlineObject is created by 'QTextInlineObject(...)' at once
    where it is handed a cute object, a list, a map or memory, which Qt reads
    as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextInlineObject back gives a copy the ritual made
    for Python, in a new cute QTextInlineObject.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextInlineObject'

  #  Qt's '~QTextInlineObject()'. Naming it makes this a value class: Python
  #  owns every C++ QTextInlineObject behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QTextInlineObjectD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QTextInlineObject::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextinlineobject.html#isValid
    """
    #  bool QTextInlineObject::isValid() const
    return self.uglySide.call('ritual_ZNK17QTextInlineObject7isValidEv')

  def rect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QTextInlineObject::rect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextinlineobject.html#rect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    self._refuseInvalid()
    #  QRectF QTextInlineObject::rect() const
    address = self.uglySide.call('ritual_ZNK17QTextInlineObject4rectEv')
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def width(self) -> float:
    """
    Calls Qt's 'qreal QTextInlineObject::width() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextinlineobject.html#width
    """
    self._refuseInvalid()
    #  qreal QTextInlineObject::width() const
    return self.uglySide.call('ritual_ZNK17QTextInlineObject5widthEv')

  def ascent(self) -> float:
    """
    Calls Qt's 'qreal QTextInlineObject::ascent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextinlineobject.html#ascent
    """
    self._refuseInvalid()
    #  qreal QTextInlineObject::ascent() const
    return self.uglySide.call('ritual_ZNK17QTextInlineObject6ascentEv')

  def descent(self) -> float:
    """
    Calls Qt's 'qreal QTextInlineObject::descent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextinlineobject.html#descent
    """
    self._refuseInvalid()
    #  qreal QTextInlineObject::descent() const
    return self.uglySide.call('ritual_ZNK17QTextInlineObject7descentEv')

  def height(self) -> float:
    """
    Calls Qt's 'qreal QTextInlineObject::height() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextinlineobject.html#height
    """
    self._refuseInvalid()
    #  qreal QTextInlineObject::height() const
    return self.uglySide.call('ritual_ZNK17QTextInlineObject6heightEv')

  def textDirection(self) -> Qt.LayoutDirection:
    """
    Calls Qt's 'Qt::LayoutDirection QTextInlineObject::textDirection()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextinlineobject.html#textDirection

    Returns
    -------

    Qt.LayoutDirection
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.LayoutDirection(number)' gives.
    """
    self._refuseInvalid()
    #  Qt::LayoutDirection QTextInlineObject::textDirection() const
    return Qt.LayoutDirection(self.uglySide.call(
        'ritual_ZNK17QTextInlineObject13textDirectionEv',
    ))

  def textPosition(self) -> int:
    """
    Calls Qt's 'int QTextInlineObject::textPosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextinlineobject.html#textPosition
    """
    self._refuseInvalid()
    #  int QTextInlineObject::textPosition() const
    return self.uglySide.call(
        'ritual_ZNK17QTextInlineObject12textPositionEv',
    )

  def formatIndex(self) -> int:
    """
    Calls Qt's 'int QTextInlineObject::formatIndex() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextinlineobject.html#formatIndex
    """
    self._refuseInvalid()
    #  int QTextInlineObject::formatIndex() const
    return self.uglySide.call('ritual_ZNK17QTextInlineObject11formatIndexEv')

  def format(self) -> QTextFormat:
    """
    Calls Qt's 'QTextFormat QTextInlineObject::format() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextinlineobject.html#format

    Returns
    -------

    QTextFormat
      A new cute QTextFormat around the copy Qt gave back. Python owns it.
    """
    self._refuseInvalid()
    #  QTextFormat QTextInlineObject::format() const
    address = self.uglySide.call('ritual_ZNK17QTextInlineObject6formatEv')
    from . import QTextFormat
    return QTextFormat._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(float)
  def setWidth(self, w: float) -> None:
    """
    Calls Qt's 'void QTextInlineObject::setWidth(qreal w)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextinlineobject.html#setWidth

    Parameters
    ----------

    w : float
      Passed on as it is.
    """
    self._refuseInvalid()
    #  void QTextInlineObject::setWidth(qreal w)
    self.uglySide.call('ritual_ZN17QTextInlineObject8setWidthEd', w)

  @overload(float)
  def setAscent(self, a: float) -> None:
    """
    Calls Qt's 'void QTextInlineObject::setAscent(qreal a)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextinlineobject.html#setAscent

    Parameters
    ----------

    a : float
      Passed on as it is.
    """
    self._refuseInvalid()
    #  void QTextInlineObject::setAscent(qreal a)
    self.uglySide.call('ritual_ZN17QTextInlineObject9setAscentEd', a)

  @overload(float)
  def setDescent(self, d: float) -> None:
    """
    Calls Qt's 'void QTextInlineObject::setDescent(qreal d)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextinlineobject.html#setDescent

    Parameters
    ----------

    d : float
      Passed on as it is.
    """
    self._refuseInvalid()
    #  void QTextInlineObject::setDescent(qreal d)
    self.uglySide.call('ritual_ZN17QTextInlineObject10setDescentEd', d)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextInlineObject:
    """
    Gives a new QTextInlineObject made by Qt's copy constructor: a C++
    QTextInlineObject of its own, which Python owns, holding what this one
    holds.
    """
    return QTextInlineObject(self)

  def __deepcopy__(self, memo: dict) -> QTextInlineObject:
    """As '__copy__': C++ copies a QTextInlineObject whole."""
    return QTextInlineObject(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QTextInlineObject::QTextInlineObject()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextinlineobject.html#QTextInlineObject
    """
    #  QTextInlineObject::QTextInlineObject()
    self._noteCreation(QTextInlineObject, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QTextInlineObjectC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTextInlineObject) -> None:
    """
    Calls Qt's 'QTextInlineObject::QTextInlineObject(const QTextInlineObject
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextinlineobject.html#QTextInlineObject

    Parameters
    ----------

    other : QTextInlineObject
      Passed on as a value: Qt reads the C++ QTextInlineObject, which stays
      Python's own.
    """
    #  QTextInlineObject::QTextInlineObject(const QTextInlineObject &other)
    self._noteCreation(QTextInlineObject, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QTextInlineObjectC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _refuseInvalid(self) -> None:
    """
    Refuses a use of an object that stands for nothing in a text, as one the
    program made itself: Qt reads the text without a look. Written by hand on
    2026-12-22 (the ledger's P220).

    Raises
    ------

    ValueError
      'isValid()' is False.
    """
    if not QTextInlineObject.isValid(self):
      raise ValueError(
          'This QTextInlineObject stands for nothing in a text: its '
          "'isValid()' is False.")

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
