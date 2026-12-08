"""
QImageReaderWriterHelpers::_qt_BuiltInFormatStruct binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qimagereaderwriterhelpers_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QImageReaderWriterHelpers::_qt_BuiltInFormatStruct to be private:
#  it declares the class in a header it calls private. cutienator does not
#  care. Qt hands objects of the class out all the same, and a class we are
#  handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class _qt_BuiltInFormatStruct(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QImageReaderWriterHelpers::_qt_BuiltInFormatStruct: a
  plain Python object standing in front of one C++
  QImageReaderWriterHelpers::_qt_BuiltInFormatStruct.

  C++ hands a QImageReaderWriterHelpers::_qt_BuiltInFormatStruct around as a
  copy, so every C++ QImageReaderWriterHelpers::_qt_BuiltInFormatStruct
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QImageReaderWriterHelpers::_qt_BuiltInFormatStruct yet.
  It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QImageReaderWriterHelpers::_qt_BuiltInFormatStruct::
    ~_qt_BuiltInFormatStruct()': the destructor: Python removes its C++
    QImageReaderWriterHelpers::_qt_BuiltInFormatStruct by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ QImageReaderWriterHelpers::_qt_BuiltInFormatStruct is created at
    the first use, not by
    'QImageReaderWriterHelpers::_qt_BuiltInFormatStruct(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QImageReaderWriterHelpers::_qt_BuiltInFormatStruct
    back gives a copy the ritual made for Python, in a new cute
    QImageReaderWriterHelpers::_qt_BuiltInFormatStruct.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QImageReaderWriterHelpers::_qt_BuiltInFormatStruct'

  #  Qt's '~QImageReaderWriterHelpers::_qt_BuiltInFormatStruct()'. Naming it
  #  makes this a value class: Python owns every C++
  #  QImageReaderWriterHelpers::_qt_BuiltInFormatStruct behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN25QImageReaderWriterHelpers23_qt_BuiltInFormatStructD1Ev')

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

  def __copy__(self) -> _qt_BuiltInFormatStruct:
    """
    Gives a new QImageReaderWriterHelpers::_qt_BuiltInFormatStruct made by
    Qt's copy constructor: a C++
    QImageReaderWriterHelpers::_qt_BuiltInFormatStruct of its own, which
    Python owns, holding what this one holds.
    """
    return _qt_BuiltInFormatStruct(self)

  def __deepcopy__(self, memo: dict) -> _qt_BuiltInFormatStruct:
    """As '__copy__': C++ copies a QImageReaderWriterHelpers::_qt_BuiltInFormatStruct whole."""
    return _qt_BuiltInFormatStruct(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QImageReaderWriterHelpers::_qt_BuiltInFormatStruct::
    _qt_BuiltInFormatStruct()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qimagereaderwriterhelpers-_qt_builtinformatstruct.html
    """
    #  QImageReaderWriterHelpers::_qt_BuiltInFormatStruct::
    #      _qt_BuiltInFormatStruct()
    self._noteCreation(_qt_BuiltInFormatStruct, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN25QImageReaderWriterHelpers23_qt_BuiltInFormatStructC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: _qt_BuiltInFormatStruct) -> None:
    """
    Notes what was given, for Qt's
    'QImageReaderWriterHelpers::_qt_BuiltInFormatStruct::
    _qt_BuiltInFormatStruct(const
    QImageReaderWriterHelpers::_qt_BuiltInFormatStruct &other)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qimagereaderwriterhelpers-_qt_builtinformatstruct.html

    Parameters
    ----------

    other : _qt_BuiltInFormatStruct
      Passed on as a value: Qt reads the C++
      QImageReaderWriterHelpers::_qt_BuiltInFormatStruct, which stays
      Python's own.
    """
    #  QImageReaderWriterHelpers::_qt_BuiltInFormatStruct::
    #      _qt_BuiltInFormatStruct(const
    #      QImageReaderWriterHelpers::_qt_BuiltInFormatStruct &other)
    self._noteCreation(_qt_BuiltInFormatStruct, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN25QImageReaderWriterHelpers23_qt_BuiltInFormatStructC1ERK'
        'S0_',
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
