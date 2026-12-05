"""
QV4::Heap::QObjectMethodOffsetStruct binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4qobjectwrapper_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Heap::QObjectMethodOffsetStruct to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QObjectMethodOffsetStruct(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Heap::QObjectMethodOffsetStruct: a plain Python
  object standing in front of one C++ QV4::Heap::QObjectMethodOffsetStruct.

  C++ hands a QV4::Heap::QObjectMethodOffsetStruct around as a copy, so every
  C++ QV4::Heap::QObjectMethodOffsetStruct behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QV4::Heap::QObjectMethodOffsetStruct yet. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QV4::Heap::QObjectMethodOffsetStruct::~QObjectMethodOffsetStruct()': the
    destructor: Python removes its C++ QV4::Heap::QObjectMethodOffsetStruct
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::Heap::QObjectMethodOffsetStruct is created at the first use,
    not by 'QV4::Heap::QObjectMethodOffsetStruct(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Heap::QObjectMethodOffsetStruct back gives a
    copy the ritual made for Python, in a new cute
    QV4::Heap::QObjectMethodOffsetStruct.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::QObjectMethodOffsetStruct'

  #  Qt's '~QV4::Heap::QObjectMethodOffsetStruct()'. Naming it makes this a
  #  value class: Python owns every C++ QV4::Heap::QObjectMethodOffsetStruct
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV44Heap25QObjectMethodOffsetStructD1Ev'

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

  def __copy__(self) -> QObjectMethodOffsetStruct:
    """
    Gives a new QV4::Heap::QObjectMethodOffsetStruct made by Qt's copy
    constructor: a C++ QV4::Heap::QObjectMethodOffsetStruct of its own, which
    Python owns, holding what this one holds.
    """
    return QObjectMethodOffsetStruct(self)

  def __deepcopy__(self, memo: dict) -> QObjectMethodOffsetStruct:
    """As '__copy__': C++ copies a QV4::Heap::QObjectMethodOffsetStruct whole."""
    return QObjectMethodOffsetStruct(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::QObjectMethodOffsetStruct::QObjectMethodOffsetStruct()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-qobjectmethodoffsetstruct.html
    """
    #  QV4::Heap::QObjectMethodOffsetStruct::QObjectMethodOffsetStruct()
    self._noteCreation(QObjectMethodOffsetStruct, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap25QObjectMethodOffsetStructC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QObjectMethodOffsetStruct) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::QObjectMethodOffsetStruct::QObjectMethodOffsetStruct(const
    QV4::Heap::QObjectMethodOffsetStruct &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-qobjectmethodoffsetstruct.html

    Parameters
    ----------

    other : QObjectMethodOffsetStruct
      Passed on as a value: Qt reads the C++
      QV4::Heap::QObjectMethodOffsetStruct, which stays Python's own.
    """
    #  QV4::Heap::QObjectMethodOffsetStruct::QObjectMethodOffsetStruct(const
    #      QV4::Heap::QObjectMethodOffsetStruct &other)
    self._noteCreation(QObjectMethodOffsetStruct, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap25QObjectMethodOffsetStructC1ERKS1_',
        self._valueOf(other, 'QV4::Heap::QObjectMethodOffsetStruct'),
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
