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

  Nothing of Qt takes a QProtobufMapEntryBase over once a program made it, so
  the C++ QProtobufMapEntryBase behind a cute one a program made is Python's
  own: it is removed, by the ritual named in '__delete_ritual__', when the
  cute object goes, and its destructor runs then, as it does in C++ at the
  end of a block. One handed to Qt by its address is Python's no more, and is
  never removed by Python.

  What exists
  -----------

  No function of Qt's QProtobufMapEntryBase yet. It can be made from Python,
  in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QProtobufMapEntryBase::~QProtobufMapEntryBase()': the destructor:
    Python removes its C++ QProtobufMapEntryBase by it, and has no other use
    for it.

  What has no ritual
  ------------------

  9 of the 11 functions Qt declares: 5 not a gap; 4 forbidden.

  What to expect
  --------------

  - The C++ QProtobufMapEntryBase is created by 'QProtobufMapEntryBase(...)'
    at once, as C++ creates it: Qt reads what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python removes the C++ QProtobufMapEntryBase a program made when its cute
    object goes, unless Qt was handed its address. One Qt made and handed out
    is Qt's, and stays.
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

  #  Qt's '~QProtobufMapEntryBase()'. C++ cannot copy the class, and nothing
  #  of Qt takes one over, so Python owns the C++ QProtobufMapEntryBase
  #  behind a cute one a program made, and removes it by this ritual when the
  #  cute object goes.
  __delete_ritual__ = 'ritual_ZN21QProtobufMapEntryBaseD1Ev'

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
    Calls Qt's 'QProtobufMapEntryBase::QProtobufMapEntryBase(QMetaType key,
    QMetaType value, StaticMetaCallFn metaCall)' at once, as C++ does: Qt
    reads what it is handed as it is now.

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
        self._valueOf(key), self._valueOf(value), self._anAddress(metaCall),
    ))
    self._getUglySide()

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
