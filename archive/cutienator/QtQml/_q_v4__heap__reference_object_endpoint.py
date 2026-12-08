"""
QV4::Heap::ReferenceObjectEndpoint binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4referenceobject_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Heap::ReferenceObjectEndpoint to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QQmlNotifierEndpoint, QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ReferenceObjectEndpoint(QQmlNotifierEndpoint):
  """
  The cute side of Qt's QV4::Heap::ReferenceObjectEndpoint: a plain Python
  object standing in front of one C++ QV4::Heap::ReferenceObjectEndpoint.

  It is built on the cute 'QQmlNotifierEndpoint', as Qt's
  QV4::Heap::ReferenceObjectEndpoint is built on Qt's QQmlNotifierEndpoint,
  and has everything that class has.

  C++ hands a QV4::Heap::ReferenceObjectEndpoint around as a copy, so every
  C++ QV4::Heap::ReferenceObjectEndpoint behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QV4::Heap::ReferenceObjectEndpoint yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::Heap::ReferenceObjectEndpoint that Python can read are attributes, 1
  in all: 'reference'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Heap::ReferenceObjectEndpoint::~ReferenceObjectEndpoint()':
    the destructor: Python removes its C++ QV4::Heap::ReferenceObjectEndpoint
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::Heap::ReferenceObjectEndpoint is created at the first use,
    not by 'QV4::Heap::ReferenceObjectEndpoint(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Heap::ReferenceObjectEndpoint back gives a copy
    the ritual made for Python, in a new cute
    QV4::Heap::ReferenceObjectEndpoint.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::ReferenceObjectEndpoint'

  #  What C++ makes a QV4::Heap::ReferenceObjectEndpoint of, unasked, where a
  #  QV4::Heap::ReferenceObjectEndpoint is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QV4::Heap::ReferenceObjectEndpoint is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QV4.Heap.ReferenceObject',)

  #  Qt's '~QV4::Heap::ReferenceObjectEndpoint()'. Naming it makes this a
  #  value class: Python owns every C++ QV4::Heap::ReferenceObjectEndpoint
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV44Heap23ReferenceObjectEndpointD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::ReferenceObjectEndpoint, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  reference = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @reference.GET
  def _getReference(self) -> Optional[QV4.Heap.ReferenceObject]:
    """
    Reads Qt's data member 'QV4::Heap::ReferenceObject *
    QV4::Heap::ReferenceObjectEndpoint::reference'.
    """
    #  reads the data member ReferenceObject *
    #      QV4::Heap::ReferenceObjectEndpoint::reference
    address = self.uglySide.call(
        'ritual_get_3QV44Heap23ReferenceObjectEndpoint9reference',
    )
    return QV4.Heap.ReferenceObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @reference.SET
  def _setReference(self, value: QV4.Heap.ReferenceObject) -> None:
    """
    Writes Qt's data member 'QV4::Heap::ReferenceObject *
    QV4::Heap::ReferenceObjectEndpoint::reference'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Heap.ReferenceObject, NoneType)):
      raise TypeException(
          'reference', value, QV4.Heap.ReferenceObject, NoneType)
    #  writes the data member ReferenceObject *
    #      QV4::Heap::ReferenceObjectEndpoint::reference
    self.uglySide.call(
        'ritual_set_3QV44Heap23ReferenceObjectEndpoint9reference',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ReferenceObjectEndpoint:
    """
    Gives a new QV4::Heap::ReferenceObjectEndpoint made by Qt's copy
    constructor: a C++ QV4::Heap::ReferenceObjectEndpoint of its own, which
    Python owns, holding what this one holds.
    """
    return ReferenceObjectEndpoint(self)

  def __deepcopy__(self, memo: dict) -> ReferenceObjectEndpoint:
    """As '__copy__': C++ copies a QV4::Heap::ReferenceObjectEndpoint whole."""
    return ReferenceObjectEndpoint(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['QV4.Heap.ReferenceObject'])
  @overload(NoneType)
  def __init__(self, reference: Optional[QV4.Heap.ReferenceObject]) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::ReferenceObjectEndpoint::ReferenceObjectEndpoint(
    ReferenceObject *reference)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobjectendpoint.html

    Parameters
    ----------

    reference : Optional[QV4.Heap.ReferenceObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QV4::Heap::ReferenceObjectEndpoint::ReferenceObjectEndpoint(
    #      ReferenceObject *reference)
    self._noteCreation(ReferenceObjectEndpoint, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV44Heap23ReferenceObjectEndpointC1EPNS0_15ReferenceObje'
        'ctE',
        self._addressOf(reference),
    ))

  @overload(THIS)
  def __init__(self, other: ReferenceObjectEndpoint) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::ReferenceObjectEndpoint::ReferenceObjectEndpoint(const
    QV4::Heap::ReferenceObjectEndpoint &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobjectendpoint.html

    Parameters
    ----------

    other : ReferenceObjectEndpoint
      Passed on as a value: Qt reads the C++
      QV4::Heap::ReferenceObjectEndpoint, which stays Python's own.
    """
    #  QV4::Heap::ReferenceObjectEndpoint::ReferenceObjectEndpoint(const
    #      QV4::Heap::ReferenceObjectEndpoint &other)
    self._noteCreation(ReferenceObjectEndpoint, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap23ReferenceObjectEndpointC1ERKS1_',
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
