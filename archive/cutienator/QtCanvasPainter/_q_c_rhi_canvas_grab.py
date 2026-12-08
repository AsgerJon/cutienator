"""
QCRhiCanvasGrab binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterrhirenderer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCRhiCanvasGrab to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QCRhiCanvasGrab(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCRhiCanvasGrab: a plain Python object standing in
  front of one C++ QCRhiCanvasGrab.

  What exists
  -----------

  No function of Qt's QCRhiCanvasGrab yet. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QCRhiCanvasGrab that Python
  can read are attributes, 2 in all: 'readbackResult', 'hasContext'; see the
  section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QCRhiCanvasGrab is created at the first use, not by
    'QCRhiCanvasGrab(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCRhiCanvasGrab.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCRhiCanvasGrab'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCRhiCanvasGrab, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  readbackResult = Field()
  hasContext = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @readbackResult.GET
  def _getReadbackResult(self) -> QRhiReadbackResult:
    """
    Reads Qt's data member 'QRhiReadbackResult
    QCRhiCanvasGrab::readbackResult' in place: what it gives stands for the
    member itself, and a change made through it changes this QCRhiCanvasGrab.
    It keeps this object alive while it is held.
    """
    #  reads the data member QRhiReadbackResult
    #      QCRhiCanvasGrab::readbackResult
    address = self.uglySide.call(
        'ritual_get_15QCRhiCanvasGrab14readbackResult',
    )
    from ..QtGui import QRhiReadbackResult
    return QRhiReadbackResult._cuteInside(address, self)

  @hasContext.GET
  def _getHasContext(self) -> bool:
    """
    Reads Qt's data member 'bool QCRhiCanvasGrab::hasContext'.
    """
    #  reads the data member bool QCRhiCanvasGrab::hasContext
    return self.uglySide.call('ritual_get_15QCRhiCanvasGrab10hasContext')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @readbackResult.SET
  def _setReadbackResult(self, value: QRhiReadbackResult) -> None:
    """
    Writes Qt's data member 'QRhiReadbackResult
    QCRhiCanvasGrab::readbackResult'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QRhiReadbackResult
    if not isinstance(value, QRhiReadbackResult):
      raise TypeException('readbackResult', value, QRhiReadbackResult)
    #  writes the data member QRhiReadbackResult
    #      QCRhiCanvasGrab::readbackResult
    self.uglySide.call(
        'ritual_set_15QCRhiCanvasGrab14readbackResult', self._valueOf(value),
    )

  @hasContext.SET
  def _setHasContext(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCRhiCanvasGrab::hasContext'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasContext', value, bool)
    #  writes the data member bool QCRhiCanvasGrab::hasContext
    self.uglySide.call('ritual_set_15QCRhiCanvasGrab10hasContext', value)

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
    Notes what was given, for Qt's 'QCRhiCanvasGrab::QCRhiCanvasGrab()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhicanvasgrab.html#QCRhiCanvasGrab
    """
    #  QCRhiCanvasGrab::QCRhiCanvasGrab()
    self._noteCreation(QCRhiCanvasGrab, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN15QCRhiCanvasGrabC1Ev',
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
