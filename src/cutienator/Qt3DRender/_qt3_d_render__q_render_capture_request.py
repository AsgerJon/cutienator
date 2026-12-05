"""
Qt3DRender::QRenderCaptureRequest binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qrendercapture_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QRenderCaptureRequest to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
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


class QRenderCaptureRequest(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::QRenderCaptureRequest: a plain Python
  object standing in front of one C++ Qt3DRender::QRenderCaptureRequest.

  C++ hands a Qt3DRender::QRenderCaptureRequest around as a copy, so every
  C++ Qt3DRender::QRenderCaptureRequest behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::QRenderCaptureRequest yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::QRenderCaptureRequest that Python can read are attributes, 2 in
  all: 'captureId', 'rect'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QRenderCaptureRequest::~QRenderCaptureRequest()': the
    destructor: Python removes its C++ Qt3DRender::QRenderCaptureRequest by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::QRenderCaptureRequest is created at the first use,
    not by 'Qt3DRender::QRenderCaptureRequest(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::QRenderCaptureRequest back gives a copy
    the ritual made for Python, in a new cute
    Qt3DRender::QRenderCaptureRequest.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QRenderCaptureRequest'

  #  Qt's '~Qt3DRender::QRenderCaptureRequest()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DRender::QRenderCaptureRequest
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender21QRenderCaptureRequestD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QRenderCaptureRequest, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  captureId = Field()
  rect = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @captureId.GET
  def _getCaptureId(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QRenderCaptureRequest::captureId'.
    """
    #  reads the data member int Qt3DRender::QRenderCaptureRequest::captureId
    return self.uglySide.call(
        'ritual_get_10Qt3DRender21QRenderCaptureRequest9captureId',
    )

  @rect.GET
  def _getRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect Qt3DRender::QRenderCaptureRequest::rect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::QRenderCaptureRequest. It keeps this
    object alive while it is held.
    """
    #  reads the data member QRect Qt3DRender::QRenderCaptureRequest::rect
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender21QRenderCaptureRequest4rect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @captureId.SET
  def _setCaptureId(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QRenderCaptureRequest::captureId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('captureId', value, int)
    #  writes the data member int
    #      Qt3DRender::QRenderCaptureRequest::captureId
    self.uglySide.call(
        'ritual_set_10Qt3DRender21QRenderCaptureRequest9captureId', value,
    )

  @rect.SET
  def _setRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect Qt3DRender::QRenderCaptureRequest::rect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('rect', value, QRect)
    #  writes the data member QRect Qt3DRender::QRenderCaptureRequest::rect
    self.uglySide.call(
        'ritual_set_10Qt3DRender21QRenderCaptureRequest4rect',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRenderCaptureRequest:
    """
    Gives a new Qt3DRender::QRenderCaptureRequest made by Qt's copy
    constructor: a C++ Qt3DRender::QRenderCaptureRequest of its own, which
    Python owns, holding what this one holds.
    """
    return QRenderCaptureRequest(self)

  def __deepcopy__(self, memo: dict) -> QRenderCaptureRequest:
    """As '__copy__': C++ copies a Qt3DRender::QRenderCaptureRequest whole."""
    return QRenderCaptureRequest(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QRenderCaptureRequest::QRenderCaptureRequest()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrendercapturerequest.html
    """
    #  Qt3DRender::QRenderCaptureRequest::QRenderCaptureRequest()
    self._noteCreation(QRenderCaptureRequest, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender21QRenderCaptureRequestC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRenderCaptureRequest) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QRenderCaptureRequest::QRenderCaptureRequest(const
    Qt3DRender::QRenderCaptureRequest &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrendercapturerequest.html

    Parameters
    ----------

    other : QRenderCaptureRequest
      Passed on as a value: Qt reads the C++
      Qt3DRender::QRenderCaptureRequest, which stays Python's own.
    """
    #  Qt3DRender::QRenderCaptureRequest::QRenderCaptureRequest(const
    #      Qt3DRender::QRenderCaptureRequest &other)
    self._noteCreation(QRenderCaptureRequest, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender21QRenderCaptureRequestC1ERKS0_',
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


#  Qt's 'QList<Qt3DRender::QRenderCaptureRequest>': the list of
#  Qt3DRender::QRenderCaptureRequest, which 'QList[QRenderCaptureRequest]'
#  gives. It is made here, so that there is one as soon as there can be a
#  Qt3DRender::QRenderCaptureRequest.
QList.createSpecialization(
    QRenderCaptureRequest, 'value',
    make='ritual_list_make_Qt3DRender__QRenderCaptureRequest',
    add='ritual_list_add_Qt3DRender__QRenderCaptureRequest',
    size='ritual_list_size_Qt3DRender__QRenderCaptureRequest',
    at='ritual_list_at_Qt3DRender__QRenderCaptureRequest',
    drop='ritual_list_drop_Qt3DRender__QRenderCaptureRequest',
)
