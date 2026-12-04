"""
QtPrivate::QCaseInsensitiveLatin1Hash binding of the Qt C++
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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QCaseInsensitiveLatin1Hash(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::QCaseInsensitiveLatin1Hash: a plain Python
  object standing in front of one C++ QtPrivate::QCaseInsensitiveLatin1Hash.

  C++ hands a QtPrivate::QCaseInsensitiveLatin1Hash around as a copy, so
  every C++ QtPrivate::QCaseInsensitiveLatin1Hash behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtPrivate::QCaseInsensitiveLatin1Hash that has a
  ritual and that Python can call so far, 2 names in all: '__call__',
  'difference'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QtPrivate::QCaseInsensitiveLatin1Hash::~QCaseInsensitiveLatin1Hash()':
    the destructor: Python removes its C++
    QtPrivate::QCaseInsensitiveLatin1Hash by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 6 functions Qt declares: 1 takes or gives a type that cannot be
  passed yet.

  What to expect
  --------------

  - The C++ QtPrivate::QCaseInsensitiveLatin1Hash is created at the first
    use, not by 'QtPrivate::QCaseInsensitiveLatin1Hash(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::QCaseInsensitiveLatin1Hash back gives a
    copy the ritual made for Python, in a new cute
    QtPrivate::QCaseInsensitiveLatin1Hash.
  - Each name of Qt's QtPrivate::QCaseInsensitiveLatin1Hash that has no cute
    function yet, 'matcher', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str, str)
  def difference(lhs: str, rhs: str) -> int:
    """
    Calls Qt's 'int QtPrivate::QCaseInsensitiveLatin1Hash::difference(char
    lhs, char rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qcaseinsensitivelatin1hash.html

    Parameters
    ----------

    lhs : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.

    rhs : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.
    """
    #  int QtPrivate::QCaseInsensitiveLatin1Hash::difference(char lhs, char
    #      rhs)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QtPrivate26QCaseInsensitiveLatin1Hash10differenceEcc',
        lhs.encode('latin-1'), rhs.encode('latin-1'))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::QCaseInsensitiveLatin1Hash'

  #  Qt's '~QtPrivate::QCaseInsensitiveLatin1Hash()'. Naming it makes this a
  #  value class: Python owns every C++ QtPrivate::QCaseInsensitiveLatin1Hash
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate26QCaseInsensitiveLatin1HashD1Ev'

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

  def __copy__(self) -> QCaseInsensitiveLatin1Hash:
    """
    Gives a new QtPrivate::QCaseInsensitiveLatin1Hash made by Qt's copy
    constructor: a C++ QtPrivate::QCaseInsensitiveLatin1Hash of its own,
    which Python owns, holding what this one holds.
    """
    return QCaseInsensitiveLatin1Hash(self)

  def __deepcopy__(self, memo: dict) -> QCaseInsensitiveLatin1Hash:
    """As '__copy__': C++ copies a QtPrivate::QCaseInsensitiveLatin1Hash whole."""
    return QCaseInsensitiveLatin1Hash(self)

  @overload(str)
  def __call__(self, c: str) -> int:
    """
    Calls Qt's 'std::size_t
    QtPrivate::QCaseInsensitiveLatin1Hash::operator()(char c) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qcaseinsensitivelatin1hash.html

    Parameters
    ----------

    c : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.
    """
    #  std::size_t QtPrivate::QCaseInsensitiveLatin1Hash::operator()(char c)
    #      const
    return self.uglySide.call(
        'ritual_ZNK9QtPrivate26QCaseInsensitiveLatin1HashclEc',
        c.encode('latin-1'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QCaseInsensitiveLatin1Hash::QCaseInsensitiveLatin1Hash()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qcaseinsensitivelatin1hash.html
    """
    #  QtPrivate::QCaseInsensitiveLatin1Hash::QCaseInsensitiveLatin1Hash()
    self._noteCreation(QCaseInsensitiveLatin1Hash, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate26QCaseInsensitiveLatin1HashC1Ev'))

  @overload(THIS)
  def __init__(self, other: QCaseInsensitiveLatin1Hash) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QCaseInsensitiveLatin1Hash::QCaseInsensitiveLatin1Hash(const
    QtPrivate::QCaseInsensitiveLatin1Hash &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qcaseinsensitivelatin1hash.html

    Parameters
    ----------

    other : QCaseInsensitiveLatin1Hash
      Passed on as a value: Qt reads the C++
      QtPrivate::QCaseInsensitiveLatin1Hash, which stays Python's own.
    """
    #  QtPrivate::QCaseInsensitiveLatin1Hash::QCaseInsensitiveLatin1Hash(
    #      const QtPrivate::QCaseInsensitiveLatin1Hash &other)
    self._noteCreation(QCaseInsensitiveLatin1Hash, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate26QCaseInsensitiveLatin1HashC1ERKS0_',
        self._valueOf(other)))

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

  @staticmethod
  def matcher(*__, **_) -> Never:
    """
    Qt's '(lambda at
    /home/builder/cutienator-build/step1/work/headers/QtCore/qlatin1stringmatcher.h:113:16)
    QtPrivate::QCaseInsensitiveLatin1Hash::matcher(char ch)': takes or gives
    a type that cannot be passed yet: (lambda at
    /home/builder/cutienator-build/step1/work/headers/QtCore/qlatin1stringmatcher.h:113:16).
    """
    raise NotImplementedError(
        "'QtPrivate.QCaseInsensitiveLatin1Hash.matcher' has no cute "
        "function yet. Qt's '(lambda at "
        "/home/builder/cutienator-build/step1/work/headers/QtCore/qlatin1str"
        "ingmatcher.h:113:16) "
        "QtPrivate::QCaseInsensitiveLatin1Hash::matcher(char ch)': takes or "
        "gives a type that cannot be passed yet: (lambda at "
        "/home/builder/cutienator-build/step1/work/headers/QtCore/qlatin1str"
        "ingmatcher.h:113:16).")
