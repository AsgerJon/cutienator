"""
QProtobufMapEntryBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtProtobuf/qprotobufmessage.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QProtobufMessage

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaType
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaType = WAIT['QMetaType']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QProtobufMapEntryBase(QProtobufMessage):
  """
  The cute side of Qt's QProtobufMapEntryBase: a plain Python object standing
  in front of one C++ QProtobufMapEntryBase.

  It is built on the cute 'QProtobufMessage', as Qt's QProtobufMapEntryBase
  is built on Qt's QProtobufMessage, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QProtobufMapEntryBase that has a ritual and that
  Python can call so far, 1 name in all: 'd_func'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QProtobufMapEntryBase::~QProtobufMapEntryBase()': the destructor:
    Python never removes a C++ QProtobufMapEntryBase.
  - Qt's 'const QProtobufMapEntryBasePrivate *QProtobufMapEntryBase::d_func()
    const': takes in Python what 'QProtobufMapEntryBasePrivate
    *QProtobufMapEntryBase::d_func()' takes.

  What has no ritual
  ------------------

  7 of the 11 functions Qt declares: 4 forbidden; 3 not a gap.

  What to expect
  --------------

  - The C++ QProtobufMapEntryBase is created at the first use, not by
    'QProtobufMapEntryBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QProtobufMapEntryBase.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QProtobufMapEntryBase'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QMetaType, QMetaType, int)
  @overload(QMetaType, QMetaType, NoneType)
  def __init__(
      self,
      key: QMetaType,
      value: QMetaType,
      metaCall: Optional[int],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QProtobufMapEntryBase::QProtobufMapEntryBase(QMetaType key, QMetaType
    value, StaticMetaCallFn metaCall)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qprotobufmapentrybase.html#QProtobufMapEntryBase

    Parameters
    ----------

    key : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    value : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    metaCall : Optional[int]
      The address of a 'void (*)(QObject *, QMetaObject::Call, int, void
      **)', which no cute class stands for, as a number: an int, passed on as
      it is. None is passed on as no address.
    """
    #  QProtobufMapEntryBase::QProtobufMapEntryBase(QMetaType key, QMetaType
    #      value, StaticMetaCallFn metaCall)
    self._noteCreation(QProtobufMapEntryBase, lambda: Rituals.callFrom(
        'QtProtobuf',
        'ritual_ZN21QProtobufMapEntryBaseC1E9QMetaTypeS0_PFvP7QObjectN11QMe'
        'taObject4CallEiPPvE',
        self._valueOf(key), self._valueOf(value), metaCall,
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

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QProtobufMapEntryBasePrivate
    *QProtobufMapEntryBase::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qprotobufmapentrybase.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QProtobufMapEntryBasePrivate *', as a
      number; None when Qt gave back no address.
    """
    #  QProtobufMapEntryBasePrivate *QProtobufMapEntryBase::d_func()
    return self.uglySide.call('ritual_ZN21QProtobufMapEntryBase6d_funcEv')
