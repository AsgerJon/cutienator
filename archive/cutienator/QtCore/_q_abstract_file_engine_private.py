"""
QAbstractFileEnginePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qabstractfileengine_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QAbstractFileEnginePrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QFileDevice

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QAbstractFileEngine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractFileEngine = WAIT['QAbstractFileEngine']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractFileEnginePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAbstractFileEnginePrivate: a plain Python object
  standing in front of one C++ QAbstractFileEnginePrivate.

  C++ hands a QAbstractFileEnginePrivate around as a copy, so every C++
  QAbstractFileEnginePrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QAbstractFileEnginePrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QAbstractFileEnginePrivate that Python can read are attributes, 3 in all:
  'fileError', 'errorString', 'q_ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAbstractFileEnginePrivate::~QAbstractFileEnginePrivate()': the
    destructor: Python removes its C++ QAbstractFileEnginePrivate by it, and
    has no other use for it.
  - Qt's 'const QAbstractFileEngine *QAbstractFileEnginePrivate::q_func()
    const': takes in Python what 'QAbstractFileEngine
    *QAbstractFileEnginePrivate::q_func()' takes.
  - Qt's 'writes the data member QFile::FileError
    QAbstractFileEnginePrivate::fileError': names the enum
    'QFile::FileError', whose class cannot be named here.

  What to expect
  --------------

  - The C++ QAbstractFileEnginePrivate is created at the first use, not by
    'QAbstractFileEnginePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QAbstractFileEnginePrivate back gives a copy the
    ritual made for Python, in a new cute QAbstractFileEnginePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractFileEnginePrivate'

  #  What C++ makes a QAbstractFileEnginePrivate of, unasked, where a
  #  QAbstractFileEnginePrivate is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QAbstractFileEnginePrivate is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QAbstractFileEngine',)

  #  Qt's '~QAbstractFileEnginePrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QAbstractFileEnginePrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QAbstractFileEnginePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractFileEnginePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  fileError = Field()
  errorString = Field()
  q_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fileError.GET
  def _getFileError(self) -> QFileDevice.FileError:
    """
    Reads Qt's data member 'QFile::FileError
    QAbstractFileEnginePrivate::fileError'.
    """
    #  reads the data member QFile::FileError
    #      QAbstractFileEnginePrivate::fileError
    return QFileDevice.FileError(self.uglySide.call(
        'ritual_get_26QAbstractFileEnginePrivate9fileError',
    ))

  @errorString.GET
  def _getErrorString(self) -> str:
    """
    Reads Qt's data member 'QString QAbstractFileEnginePrivate::errorString'.
    """
    #  reads the data member QString QAbstractFileEnginePrivate::errorString
    return self.uglySide.call(
        'ritual_get_26QAbstractFileEnginePrivate11errorString',
    )

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QAbstractFileEngine]:
    """
    Reads Qt's data member 'QAbstractFileEngine *
    QAbstractFileEnginePrivate::q_ptr'.
    """
    #  reads the data member QAbstractFileEngine *const
    #      QAbstractFileEnginePrivate::q_ptr
    address = self.uglySide.call(
        'ritual_get_26QAbstractFileEnginePrivate5q_ptr',
    )
    from . import QAbstractFileEngine
    return QAbstractFileEngine._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @errorString.SET
  def _setErrorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QAbstractFileEnginePrivate::errorString'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('errorString', value, str)
    #  writes the data member QString QAbstractFileEnginePrivate::errorString
    self.uglySide.call(
        'ritual_set_26QAbstractFileEnginePrivate11errorString', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAbstractFileEnginePrivate:
    """
    Gives a new QAbstractFileEnginePrivate made by Qt's copy constructor: a
    C++ QAbstractFileEnginePrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QAbstractFileEnginePrivate(self)

  def __deepcopy__(self, memo: dict) -> QAbstractFileEnginePrivate:
    """As '__copy__': C++ copies a QAbstractFileEnginePrivate whole."""
    return QAbstractFileEnginePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QAbstractFileEngine)
  @overload(NoneType)
  def __init__(self, q: Optional[QAbstractFileEngine]) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractFileEnginePrivate::QAbstractFileEnginePrivate(
    QAbstractFileEngine *q)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractfileengineprivate.html

    Parameters
    ----------

    q : Optional[QAbstractFileEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QAbstractFileEnginePrivate::QAbstractFileEnginePrivate(
    #      QAbstractFileEngine *q)
    self._noteCreation(QAbstractFileEnginePrivate, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN26QAbstractFileEnginePrivateC1EP19QAbstractFileEngine',
        self._addressOf(q),
    ))

  @overload(THIS)
  def __init__(self, other: QAbstractFileEnginePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractFileEnginePrivate::QAbstractFileEnginePrivate(const
    QAbstractFileEnginePrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractfileengineprivate.html

    Parameters
    ----------

    other : QAbstractFileEnginePrivate
      Passed on as a value: Qt reads the C++ QAbstractFileEnginePrivate,
      which stays Python's own.
    """
    #  QAbstractFileEnginePrivate::QAbstractFileEnginePrivate(const
    #      QAbstractFileEnginePrivate &other)
    self._noteCreation(QAbstractFileEnginePrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN26QAbstractFileEnginePrivateC1ERKS_',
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

  def q_func(self) -> Optional[QAbstractFileEngine]:
    """
    Calls Qt's 'QAbstractFileEngine *QAbstractFileEnginePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractfileengineprivate.html#q_func

    Returns
    -------

    Optional[QAbstractFileEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractFileEngine *QAbstractFileEnginePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN26QAbstractFileEnginePrivate6q_funcEv',
    )
    from . import QAbstractFileEngine
    return QAbstractFileEngine._cuteAt(address)
