"""
QRhiBufferDataPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhi_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QRhiBufferDataPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QRhiBufferDataPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiBufferDataPrivate: a plain Python object standing
  in front of one C++ QRhiBufferDataPrivate.

  What exists
  -----------

  No function of Qt's QRhiBufferDataPrivate yet. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QRhiBufferDataPrivate
  that Python can read are attributes, 3 in all: 'ref', 'size', 'largeData';
  see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  4 of the 5 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QRhiBufferDataPrivate is created at the first use, not by
    'QRhiBufferDataPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRhiBufferDataPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiBufferDataPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiBufferDataPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  ref = Field()
  size = Field()
  largeData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.GET
  def _getRef(self) -> int:
    """
    Reads Qt's data member 'int QRhiBufferDataPrivate::ref'.
    """
    #  reads the data member int QRhiBufferDataPrivate::ref
    return self.uglySide.call('ritual_get_21QRhiBufferDataPrivate3ref')

  @size.GET
  def _getSize(self) -> int:
    """
    Reads Qt's data member 'quint32 QRhiBufferDataPrivate::size'.
    """
    #  reads the data member quint32 QRhiBufferDataPrivate::size
    return self.uglySide.call('ritual_get_21QRhiBufferDataPrivate4size')

  @largeData.GET
  def _getLargeData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QRhiBufferDataPrivate::largeData' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QRhiBufferDataPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QRhiBufferDataPrivate::largeData
    address = self.uglySide.call(
        'ritual_get_21QRhiBufferDataPrivate9largeData',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.SET
  def _setRef(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRhiBufferDataPrivate::ref'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ref', value, int)
    #  writes the data member int QRhiBufferDataPrivate::ref
    self.uglySide.call('ritual_set_21QRhiBufferDataPrivate3ref', value)

  @size.SET
  def _setSize(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QRhiBufferDataPrivate::size'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('size', value, int)
    #  writes the data member quint32 QRhiBufferDataPrivate::size
    self.uglySide.call('ritual_set_21QRhiBufferDataPrivate4size', value)

  @largeData.SET
  def _setLargeData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QRhiBufferDataPrivate::largeData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('largeData', value, QByteArray)
    #  writes the data member QByteArray QRhiBufferDataPrivate::largeData
    self.uglySide.call(
        'ritual_set_21QRhiBufferDataPrivate9largeData', self._valueOf(value),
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
    Notes what was given, for Qt's
    'QRhiBufferDataPrivate::QRhiBufferDataPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhibufferdataprivate.html#QRhiBufferDataPrivate
    """
    #  QRhiBufferDataPrivate::QRhiBufferDataPrivate()
    self._noteCreation(QRhiBufferDataPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QRhiBufferDataPrivateC1Ev',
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
