"""
QDomImplementationPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtXml/6.12.0/QtXml/private/qdom_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QDomImplementationPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QDomImplementationPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDomImplementationPrivate: a plain Python object
  standing in front of one C++ QDomImplementationPrivate.

  C++ hands a QDomImplementationPrivate around as a copy, so every C++
  QDomImplementationPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDomImplementationPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'clone'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's
  QDomImplementationPrivate that Python can read are attributes, 1 in all:
  'ref'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDomImplementationPrivate::~QDomImplementationPrivate()': the
    destructor: Python removes its C++ QDomImplementationPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QDomImplementationPrivate is created at the first use, not by
    'QDomImplementationPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDomImplementationPrivate back gives a copy the
    ritual made for Python, in a new cute QDomImplementationPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDomImplementationPrivate'

  #  Qt's '~QDomImplementationPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QDomImplementationPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QDomImplementationPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDomImplementationPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  ref = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.GET
  def _getRef(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QDomImplementationPrivate::ref' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QDomImplementationPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QAtomicInt QDomImplementationPrivate::ref
    address = self.uglySide.call(
        'ritual_get_25QDomImplementationPrivate3ref',
    )
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.SET
  def _setRef(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QDomImplementationPrivate::ref'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('ref', value, QAtomicInt)
    #  writes the data member QAtomicInt QDomImplementationPrivate::ref
    self.uglySide.call(
        'ritual_set_25QDomImplementationPrivate3ref', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDomImplementationPrivate:
    """
    Gives a new QDomImplementationPrivate made by Qt's copy constructor: a
    C++ QDomImplementationPrivate of its own, which Python owns, holding what
    this one holds.
    """
    return QDomImplementationPrivate(self)

  def __deepcopy__(self, memo: dict) -> QDomImplementationPrivate:
    """As '__copy__': C++ copies a QDomImplementationPrivate whole."""
    return QDomImplementationPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QDomImplementationPrivate::QDomImplementationPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomimplementationprivate.html
    """
    #  QDomImplementationPrivate::QDomImplementationPrivate()
    self._noteCreation(QDomImplementationPrivate, lambda: Rituals.callFrom(
        'QtXml', 'ritual_ZN25QDomImplementationPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QDomImplementationPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QDomImplementationPrivate::QDomImplementationPrivate(const
    QDomImplementationPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomimplementationprivate.html

    Parameters
    ----------

    other : QDomImplementationPrivate
      Passed on as a value: Qt reads the C++ QDomImplementationPrivate, which
      stays Python's own.
    """
    #  QDomImplementationPrivate::QDomImplementationPrivate(const
    #      QDomImplementationPrivate &other)
    self._noteCreation(QDomImplementationPrivate, lambda: Rituals.callFrom(
        'QtXml', 'ritual_ZN25QDomImplementationPrivateC1ERKS_',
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

  def clone(self) -> Optional[QDomImplementationPrivate]:
    """
    Calls Qt's 'QDomImplementationPrivate
    *QDomImplementationPrivate::clone()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomimplementationprivate.html#clone

    Returns
    -------

    Optional[QDomImplementationPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDomImplementationPrivate *QDomImplementationPrivate::clone()
    address = self.uglySide.call(
        'ritual_ZN25QDomImplementationPrivate5cloneEv',
    )
    return QDomImplementationPrivate._cuteAt(address)
