"""
QtPrivate::QCaseSensitiveLatin1Hash binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qlatin1stringmatcher.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QCaseSensitiveLatin1Hash(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::QCaseSensitiveLatin1Hash: a plain Python
  object standing in front of one C++ QtPrivate::QCaseSensitiveLatin1Hash.

  C++ hands a QtPrivate::QCaseSensitiveLatin1Hash around as a copy, so every
  C++ QtPrivate::QCaseSensitiveLatin1Hash behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QtPrivate::QCaseSensitiveLatin1Hash that has a
  ritual and that Python can call so far, 1 name in all: '__call__'. It can
  be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::QCaseSensitiveLatin1Hash::~QCaseSensitiveLatin1Hash()':
    the destructor: Python removes its C++
    QtPrivate::QCaseSensitiveLatin1Hash by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QtPrivate::QCaseSensitiveLatin1Hash is created at the first use,
    not by 'QtPrivate::QCaseSensitiveLatin1Hash(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::QCaseSensitiveLatin1Hash back gives a copy
    the ritual made for Python, in a new cute
    QtPrivate::QCaseSensitiveLatin1Hash.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::QCaseSensitiveLatin1Hash'

  #  Qt's '~QtPrivate::QCaseSensitiveLatin1Hash()'. Naming it makes this a
  #  value class: Python owns every C++ QtPrivate::QCaseSensitiveLatin1Hash
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate24QCaseSensitiveLatin1HashD1Ev'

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

  def __copy__(self) -> QCaseSensitiveLatin1Hash:
    """
    Gives a new QtPrivate::QCaseSensitiveLatin1Hash made by Qt's copy
    constructor: a C++ QtPrivate::QCaseSensitiveLatin1Hash of its own, which
    Python owns, holding what this one holds.
    """
    return QCaseSensitiveLatin1Hash(self)

  def __deepcopy__(self, memo: dict) -> QCaseSensitiveLatin1Hash:
    """As '__copy__': C++ copies a QtPrivate::QCaseSensitiveLatin1Hash whole."""
    return QCaseSensitiveLatin1Hash(self)

  @overload(str)
  def __call__(self, c: str) -> int:
    """
    Calls Qt's 'std::size_t
    QtPrivate::QCaseSensitiveLatin1Hash::operator()(char c) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qcasesensitivelatin1hash.html#operator()

    Parameters
    ----------

    c : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.
    """
    #  std::size_t QtPrivate::QCaseSensitiveLatin1Hash::operator()(char c)
    #      const
    return self.uglySide.call(
        'ritual_ZNK9QtPrivate24QCaseSensitiveLatin1HashclEc',
        c.encode('latin-1'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QCaseSensitiveLatin1Hash::QCaseSensitiveLatin1Hash()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qcasesensitivelatin1hash.html
    """
    #  QtPrivate::QCaseSensitiveLatin1Hash::QCaseSensitiveLatin1Hash()
    self._noteCreation(QCaseSensitiveLatin1Hash, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate24QCaseSensitiveLatin1HashC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCaseSensitiveLatin1Hash) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QCaseSensitiveLatin1Hash::QCaseSensitiveLatin1Hash(const
    QtPrivate::QCaseSensitiveLatin1Hash &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qcasesensitivelatin1hash.html

    Parameters
    ----------

    other : QCaseSensitiveLatin1Hash
      Passed on as a value: Qt reads the C++
      QtPrivate::QCaseSensitiveLatin1Hash, which stays Python's own.
    """
    #  QtPrivate::QCaseSensitiveLatin1Hash::QCaseSensitiveLatin1Hash(const
    #      QtPrivate::QCaseSensitiveLatin1Hash &other)
    self._noteCreation(QCaseSensitiveLatin1Hash, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate24QCaseSensitiveLatin1HashC1ERKS0_',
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
