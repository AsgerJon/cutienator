"""
QCanvasLinearGradientBrushPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcanvasgradient_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QCanvasLinearGradientBrushPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QCanvasBrushPrivate, QCanvasGradientBrushPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QColor
  from . import QCPaint, QCanvasPainter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCanvasPainter = WAIT['QCanvasPainter']
  QColor = WAIT['QColor']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCanvasLinearGradientBrushPrivate(QCanvasGradientBrushPrivate):
  """
  The cute side of Qt's QCanvasLinearGradientBrushPrivate: a plain Python
  object standing in front of one C++ QCanvasLinearGradientBrushPrivate.

  It is built on the cute 'QCanvasGradientBrushPrivate', as Qt's
  QCanvasLinearGradientBrushPrivate is built on Qt's
  QCanvasGradientBrushPrivate, and has everything that class has.

  C++ hands a QCanvasLinearGradientBrushPrivate around as a copy, so every
  C++ QCanvasLinearGradientBrushPrivate behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QCanvasLinearGradientBrushPrivate that has a ritual
  and that Python can call so far, 3 names in all: 'createPaint',
  'createLinearGradient', 'clone'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QCanvasLinearGradientBrushPrivate::~QCanvasLinearGradientBrushPrivate(
    )': the destructor: Python removes its C++
    QCanvasLinearGradientBrushPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCanvasLinearGradientBrushPrivate is created at the first use,
    not by 'QCanvasLinearGradientBrushPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCanvasLinearGradientBrushPrivate back gives a copy
    the ritual made for Python, in a new cute
    QCanvasLinearGradientBrushPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCanvasLinearGradientBrushPrivate'

  #  A C++ QCanvasLinearGradientBrushPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCanvasLinearGradientBrushPrivate'

  #  Qt's '~QCanvasLinearGradientBrushPrivate()'. Naming it makes this a
  #  value class: Python owns every C++ QCanvasLinearGradientBrushPrivate
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN33QCanvasLinearGradientBrushPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QCanvasPainter)
  @overload(NoneType)
  def createPaint(self, painter: Optional[QCanvasPainter]) -> QCPaint:
    """
    Calls Qt's 'QCPaint
    QCanvasLinearGradientBrushPrivate::createPaint(QCanvasPainter *painter)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaslineargradientbrushprivate.html#createPaint

    Parameters
    ----------

    painter : Optional[QCanvasPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QCPaint
      A new cute QCPaint around the copy Qt gave back. Python owns it.
    """
    #  QCPaint QCanvasLinearGradientBrushPrivate::createPaint(QCanvasPainter
    #      *painter) const
    ritual = (
        'ritual_ZNK33QCanvasLinearGradientBrushPrivate11createPaintEP14QCan'
        'vasPainter')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK33QCanvasLinearGradientBrushPrivate11createPaintEP'
          '14QCanvasPainter')
    address = self.uglySide.call(ritual, self._addressOf(painter))
    from . import QCPaint
    return QCPaint._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCanvasLinearGradientBrushPrivate:
    """
    Gives a new QCanvasLinearGradientBrushPrivate made by Qt's copy
    constructor: a C++ QCanvasLinearGradientBrushPrivate of its own, which
    Python owns, holding what this one holds.
    """
    return QCanvasLinearGradientBrushPrivate(self)

  def __deepcopy__(self, memo: dict) -> QCanvasLinearGradientBrushPrivate:
    """As '__copy__': C++ copies a QCanvasLinearGradientBrushPrivate whole."""
    return QCanvasLinearGradientBrushPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCanvasLinearGradientBrushPrivate::QCanvasLinearGradientBrushPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaslineargradientbrushprivate.html
    """
    #  QCanvasLinearGradientBrushPrivate::QCanvasLinearGradientBrushPrivate()
    self._noteCreation(
        QCanvasLinearGradientBrushPrivate, lambda: Rituals.callFrom(
            'QtCanvasPainter',
            'ritual_ZN33QCanvasLinearGradientBrushPrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, a0: QCanvasLinearGradientBrushPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QCanvasLinearGradientBrushPrivate::QCanvasLinearGradientBrushPrivate(
    const QCanvasLinearGradientBrushPrivate &a0)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaslineargradientbrushprivate.html

    Parameters
    ----------

    a0 : QCanvasLinearGradientBrushPrivate
      Passed on as a value: Qt reads the C++
      QCanvasLinearGradientBrushPrivate, which stays Python's own.
    """
    #  QCanvasLinearGradientBrushPrivate::
    #      QCanvasLinearGradientBrushPrivate(const
    #      QCanvasLinearGradientBrushPrivate &a0)
    self._noteCreation(
        QCanvasLinearGradientBrushPrivate, lambda: Rituals.callFrom(
            'QtCanvasPainter',
            'ritual_ZN33QCanvasLinearGradientBrushPrivateC1ERKS_',
            self._valueOf(a0),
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

  @overload(QColor, QColor, int)
  def createLinearGradient(
      self,
      iColor: QColor,
      oColor: QColor,
      imageId: int,
  ) -> None:
    """
    Calls Qt's 'void
    QCanvasLinearGradientBrushPrivate::createLinearGradient(QColor iColor,
    QColor oColor, int imageId) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaslineargradientbrushprivate.html

    Parameters
    ----------

    iColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    oColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    imageId : int
      Passed on as it is.
    """
    #  void QCanvasLinearGradientBrushPrivate::createLinearGradient(QColor
    #      iColor, QColor oColor, int imageId) const
    self.uglySide.call(
        'ritual_ZNK33QCanvasLinearGradientBrushPrivate20createLinearGradien'
        'tE6QColorS0_i',
        self._valueOf(iColor), self._valueOf(oColor), imageId,
    )

  def clone(self) -> Optional[QCanvasBrushPrivate]:
    """
    Calls Qt's 'QCanvasBrushPrivate
    *QCanvasLinearGradientBrushPrivate::clone()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaslineargradientbrushprivate.html#clone

    Returns
    -------

    Optional[QCanvasBrushPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCanvasBrushPrivate *QCanvasLinearGradientBrushPrivate::clone()
    ritual = 'ritual_ZN33QCanvasLinearGradientBrushPrivate5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN33QCanvasLinearGradientBrushPrivate5cloneEv'
    address = self.uglySide.call(ritual)
    return QCanvasBrushPrivate._cuteAt(address)
