"""
QAbstractConcatenable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qstringbuilder.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QChar, QLatin1String
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QChar = WAIT['QChar']
  QLatin1String = WAIT['QLatin1String']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractConcatenable(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAbstractConcatenable: a plain Python object standing
  in front of one C++ QAbstractConcatenable.

  C++ hands a QAbstractConcatenable around as a copy, so every C++
  QAbstractConcatenable behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QAbstractConcatenable that has a ritual and that
  Python can call so far, 1 name in all: 'appendLatin1To'. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAbstractConcatenable::~QAbstractConcatenable()': the destructor:
    Python removes its C++ QAbstractConcatenable by it, and has no other use
    for it.

  What has no ritual
  ------------------

  2 of the 6 functions Qt declares: 2 takes or gives a type that cannot be
  passed yet.

  What to expect
  --------------

  - The C++ QAbstractConcatenable is created at the first use, not by
    'QAbstractConcatenable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QAbstractConcatenable back gives a copy the ritual
    made for Python, in a new cute QAbstractConcatenable.
  - Each name of Qt's QAbstractConcatenable that has no cute function yet,
    'convertFromAscii', 'convertFromUtf8', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QLatin1String, QChar)
  @overload(QLatin1String, NoneType)
  def appendLatin1To(in_: QLatin1String, out: Optional[QChar]) -> None:
    """
    Calls Qt's 'void QAbstractConcatenable::appendLatin1To(QLatin1StringView
    in, QChar *out)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractconcatenable.html#appendLatin1To

    Parameters
    ----------

    in_ : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    out : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractConcatenable::appendLatin1To(QLatin1StringView in, QChar
    #      *out)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN21QAbstractConcatenable14appendLatin1ToE13QLatin1StringP5'
        'QChar',
        CuteMixin._valueOf(in_), CuteMixin._addressOf(out),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractConcatenable'

  #  Qt's '~QAbstractConcatenable()'. Naming it makes this a value class:
  #  Python owns every C++ QAbstractConcatenable behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QAbstractConcatenableD1Ev'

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

  def __copy__(self) -> QAbstractConcatenable:
    """
    Gives a new QAbstractConcatenable made by Qt's copy constructor: a C++
    QAbstractConcatenable of its own, which Python owns, holding what this
    one holds.
    """
    return QAbstractConcatenable(self)

  def __deepcopy__(self, memo: dict) -> QAbstractConcatenable:
    """As '__copy__': C++ copies a QAbstractConcatenable whole."""
    return QAbstractConcatenable(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractConcatenable::QAbstractConcatenable()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractconcatenable.html#QAbstractConcatenable
    """
    #  QAbstractConcatenable::QAbstractConcatenable()
    self._noteCreation(QAbstractConcatenable, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN21QAbstractConcatenableC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QAbstractConcatenable) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractConcatenable::QAbstractConcatenable(const QAbstractConcatenable
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractconcatenable.html#QAbstractConcatenable

    Parameters
    ----------

    other : QAbstractConcatenable
      Passed on as a value: Qt reads the C++ QAbstractConcatenable, which
      stays Python's own.
    """
    #  QAbstractConcatenable::QAbstractConcatenable(const
    #      QAbstractConcatenable &other)
    self._noteCreation(QAbstractConcatenable, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN21QAbstractConcatenableC1ERKS_',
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

  @staticmethod
  def convertFromAscii(*__, **_) -> Never:
    """
    Qt's 'void QAbstractConcatenable::convertFromAscii(char a, QChar *&out)':
    takes or gives a type that cannot be passed yet: QChar *&.
    """
    raise NotImplementedError(
        "'QAbstractConcatenable.convertFromAscii' has no cute function yet. "
        "Qt's 'void QAbstractConcatenable::convertFromAscii(char a, QChar "
        "*&out)': takes or gives a type that cannot be passed yet: QChar *&."
    )

  @staticmethod
  def convertFromUtf8(*__, **_) -> Never:
    """
    Qt's 'void QAbstractConcatenable::convertFromUtf8(QByteArrayView in,
    QChar *&out)': takes or gives a type that cannot be passed yet: QChar *&.
    """
    raise NotImplementedError(
        "'QAbstractConcatenable.convertFromUtf8' has no cute function yet. "
        "Qt's 'void QAbstractConcatenable::convertFromUtf8(QByteArrayView "
        "in, QChar *&out)': takes or gives a type that cannot be passed "
        "yet: QChar *&.")
