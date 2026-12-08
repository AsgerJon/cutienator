"""
QRhiReadbackResult binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from . import QRhiTexture


class QRhiReadbackResult(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiReadbackResult: a plain Python object standing in
  front of one C++ QRhiReadbackResult.

  C++ hands a QRhiReadbackResult around as a copy, so every C++
  QRhiReadbackResult behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QRhiReadbackResult yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QRhiReadbackResult that
  Python can read are attributes, 3 in all: 'format', 'pixelSize', 'data';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiReadbackResult::~QRhiReadbackResult()': the destructor: Python
    removes its C++ QRhiReadbackResult by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QRhiReadbackResult is created at the first use, not by
    'QRhiReadbackResult(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiReadbackResult back gives a copy the ritual made
    for Python, in a new cute QRhiReadbackResult.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiReadbackResult'

  #  Qt's '~QRhiReadbackResult()'. Naming it makes this a value class: Python
  #  owns every C++ QRhiReadbackResult behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QRhiReadbackResultD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiReadbackResult, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  format = Field()
  pixelSize = Field()
  data = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @format.GET
  def _getFormat(self) -> QRhiTexture.Format:
    """
    Reads Qt's data member 'QRhiTexture::Format QRhiReadbackResult::format'.
    """
    #  reads the data member QRhiTexture::Format QRhiReadbackResult::format
    return QRhiTexture.Format(self.uglySide.call(
        'ritual_get_18QRhiReadbackResult6format',
    ))

  @pixelSize.GET
  def _getPixelSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QRhiReadbackResult::pixelSize' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QRhiReadbackResult. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize QRhiReadbackResult::pixelSize
    address = self.uglySide.call('ritual_get_18QRhiReadbackResult9pixelSize')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @data.GET
  def _getData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QRhiReadbackResult::data' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QRhiReadbackResult. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QRhiReadbackResult::data
    address = self.uglySide.call('ritual_get_18QRhiReadbackResult4data')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @format.SET
  def _setFormat(self, value: QRhiTexture.Format) -> None:
    """
    Writes Qt's data member 'QRhiTexture::Format QRhiReadbackResult::format'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiTexture.Format):
      raise TypeException('format', value, QRhiTexture.Format)
    #  writes the data member QRhiTexture::Format QRhiReadbackResult::format
    self.uglySide.call('ritual_set_18QRhiReadbackResult6format', value.value)

  @pixelSize.SET
  def _setPixelSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QRhiReadbackResult::pixelSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('pixelSize', value, QSize)
    #  writes the data member QSize QRhiReadbackResult::pixelSize
    self.uglySide.call(
        'ritual_set_18QRhiReadbackResult9pixelSize', self._valueOf(value),
    )

  @data.SET
  def _setData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QRhiReadbackResult::data'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('data', value, QByteArray)
    #  writes the data member QByteArray QRhiReadbackResult::data
    self.uglySide.call(
        'ritual_set_18QRhiReadbackResult4data', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiReadbackResult:
    """
    Gives a new QRhiReadbackResult made by Qt's copy constructor: a C++
    QRhiReadbackResult of its own, which Python owns, holding what this one
    holds.
    """
    return QRhiReadbackResult(self)

  def __deepcopy__(self, memo: dict) -> QRhiReadbackResult:
    """As '__copy__': C++ copies a QRhiReadbackResult whole."""
    return QRhiReadbackResult(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiReadbackResult::QRhiReadbackResult()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhireadbackresult.html#QRhiReadbackResult
    """
    #  QRhiReadbackResult::QRhiReadbackResult()
    self._noteCreation(QRhiReadbackResult, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QRhiReadbackResultC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRhiReadbackResult) -> None:
    """
    Notes what was given, for Qt's
    'QRhiReadbackResult::QRhiReadbackResult(const QRhiReadbackResult
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhireadbackresult.html#QRhiReadbackResult

    Parameters
    ----------

    other : QRhiReadbackResult
      Passed on as a value: Qt reads the C++ QRhiReadbackResult, which stays
      Python's own.
    """
    #  QRhiReadbackResult::QRhiReadbackResult(const QRhiReadbackResult
    #      &other)
    self._noteCreation(QRhiReadbackResult, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QRhiReadbackResultC1ERKS_',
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


#  Qt's 'QList<QRhiReadbackResult *>': the list of QRhiReadbackResult, which
#  'QList[QRhiReadbackResult]' gives. It is made here, so that there is one
#  as soon as there can be a QRhiReadbackResult.
QList.createSpecialization(
    QRhiReadbackResult, 'address',
    make='ritual_list_make_QRhiReadbackResult_ptr',
    add='ritual_list_add_QRhiReadbackResult_ptr',
    size='ritual_list_size_QRhiReadbackResult_ptr',
    at='ritual_list_at_QRhiReadbackResult_ptr',
    drop='ritual_list_drop_QRhiReadbackResult_ptr',
)
