"""
QtMultimediaPrivate::DeleteLaterDeleter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qmultimediautils_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QtMultimediaPrivate::DeleteLaterDeleter to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class DeleteLaterDeleter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtMultimediaPrivate::DeleteLaterDeleter: a plain
  Python object standing in front of one C++
  QtMultimediaPrivate::DeleteLaterDeleter.

  C++ hands a QtMultimediaPrivate::DeleteLaterDeleter around as a copy, so
  every C++ QtMultimediaPrivate::DeleteLaterDeleter behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtMultimediaPrivate::DeleteLaterDeleter that has a
  ritual and that Python can call so far, 1 name in all: '__call__'. It can
  be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtMultimediaPrivate::DeleteLaterDeleter::~DeleteLaterDeleter()':
    the destructor: Python removes its C++
    QtMultimediaPrivate::DeleteLaterDeleter by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QtMultimediaPrivate::DeleteLaterDeleter is created at the first
    use, not by 'QtMultimediaPrivate::DeleteLaterDeleter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMultimediaPrivate::DeleteLaterDeleter back gives a
    copy the ritual made for Python, in a new cute
    QtMultimediaPrivate::DeleteLaterDeleter.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMultimediaPrivate::DeleteLaterDeleter'

  #  Qt's '~QtMultimediaPrivate::DeleteLaterDeleter()'. Naming it makes this
  #  a value class: Python owns every C++
  #  QtMultimediaPrivate::DeleteLaterDeleter behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN19QtMultimediaPrivate18DeleteLaterDeleterD1Ev')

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

  def __copy__(self) -> DeleteLaterDeleter:
    """
    Gives a new QtMultimediaPrivate::DeleteLaterDeleter made by Qt's copy
    constructor: a C++ QtMultimediaPrivate::DeleteLaterDeleter of its own,
    which Python owns, holding what this one holds.
    """
    return DeleteLaterDeleter(self)

  def __deepcopy__(self, memo: dict) -> DeleteLaterDeleter:
    """As '__copy__': C++ copies a QtMultimediaPrivate::DeleteLaterDeleter whole."""
    return DeleteLaterDeleter(self)

  @overload(QObject)
  @overload(NoneType)
  def __call__(self, ptr: Optional[QObject]) -> None:
    """
    Calls Qt's 'void
    QtMultimediaPrivate::DeleteLaterDeleter::operator()(QObject *ptr) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-deletelaterdeleter.html

    Parameters
    ----------

    ptr : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QtMultimediaPrivate::DeleteLaterDeleter::operator()(QObject *ptr)
    #      const
    self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate18DeleteLaterDeleterclEP7QObject',
        self._addressOf(ptr, 'QObject'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::DeleteLaterDeleter::DeleteLaterDeleter()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-deletelaterdeleter.html
    """
    #  QtMultimediaPrivate::DeleteLaterDeleter::DeleteLaterDeleter()
    self._noteCreation(DeleteLaterDeleter, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN19QtMultimediaPrivate18DeleteLaterDeleterC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: DeleteLaterDeleter) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::DeleteLaterDeleter::DeleteLaterDeleter(const
    QtMultimediaPrivate::DeleteLaterDeleter &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-deletelaterdeleter.html

    Parameters
    ----------

    other : DeleteLaterDeleter
      Passed on as a value: Qt reads the C++
      QtMultimediaPrivate::DeleteLaterDeleter, which stays Python's own.
    """
    #  QtMultimediaPrivate::DeleteLaterDeleter::DeleteLaterDeleter(const
    #      QtMultimediaPrivate::DeleteLaterDeleter &other)
    self._noteCreation(DeleteLaterDeleter, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN19QtMultimediaPrivate18DeleteLaterDeleterC1ERKS0_',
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
