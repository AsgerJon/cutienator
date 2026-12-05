"""
QWaylandResource binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/qwaylandresource.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWaylandResource(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWaylandResource: a plain Python object standing in
  front of one C++ QWaylandResource.

  C++ hands a QWaylandResource around as a copy, so every C++
  QWaylandResource behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QWaylandResource that has a ritual and that Python
  can call so far, 1 name in all: 'resource'. It can be made from Python, in
  3 ways; see '__init__'. The data members of Qt's QWaylandResource that
  Python can read are attributes, 1 in all: 'm_resource'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QWaylandResource::qt_qmlMarker_uncreatable()': one of Qt's own
    inner workings.
  - Qt's 'QWaylandResource::~QWaylandResource()': the destructor: Python
    removes its C++ QWaylandResource by it, and has no other use for it.
  - Qt's 'writes the data member wl_resource * QWaylandResource::m_resource':
    a data member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  3 of the 9 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QWaylandResource is created at the first use, not by
    'QWaylandResource(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWaylandResource back gives a copy the ritual made
    for Python, in a new cute QWaylandResource.
  """

  #  The enums Qt writes inside QWaylandResource, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QWaylandResource::QmlIsUncreatable' of Qt, with the 1 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    yes = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWaylandResource'

  #  Qt's '~QWaylandResource()'. Naming it makes this a value class: Python
  #  owns every C++ QWaylandResource behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QWaylandResourceD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWaylandResource, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_resource = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_resource.GET
  def _getM_resource(self) -> Optional[int]:
    """
    Reads Qt's data member 'wl_resource * QWaylandResource::m_resource'.
    """
    #  reads the data member wl_resource * QWaylandResource::m_resource
    return self.uglySide.call('ritual_get_16QWaylandResource10m_resource')

  def resource(self) -> Optional[int]:
    """
    Calls Qt's 'wl_resource *QWaylandResource::resource() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandresource.html#resource

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'wl_resource *', as a number; None when Qt
      gave back no address.
    """
    #  wl_resource *QWaylandResource::resource() const
    return self.uglySide.call('ritual_ZNK16QWaylandResource8resourceEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QWaylandResource:
    """
    Gives a new QWaylandResource made by Qt's copy constructor: a C++
    QWaylandResource of its own, which Python owns, holding what this one
    holds.
    """
    return QWaylandResource(self)

  def __deepcopy__(self, memo: dict) -> QWaylandResource:
    """As '__copy__': C++ copies a QWaylandResource whole."""
    return QWaylandResource(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QWaylandResource::QWaylandResource()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandresource.html#QWaylandResource
    """
    #  QWaylandResource::QWaylandResource()
    self._noteCreation(QWaylandResource, lambda: Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_ZN16QWaylandResourceC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QWaylandResource) -> None:
    """
    Notes what was given, for Qt's 'QWaylandResource::QWaylandResource(const
    QWaylandResource &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandresource.html#QWaylandResource

    Parameters
    ----------

    other : QWaylandResource
      Passed on as a value: Qt reads the C++ QWaylandResource, which stays
      Python's own.
    """
    #  QWaylandResource::QWaylandResource(const QWaylandResource &other)
    self._noteCreation(QWaylandResource, lambda: Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_ZN16QWaylandResourceC1ERKS_',
        self._valueOf(other),
    ))

  @overload(int)
  @overload(NoneType)
  def __init__(self, resource: Optional[int]) -> None:
    """
    Notes what was given, for Qt's
    'QWaylandResource::QWaylandResource(wl_resource *resource)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandresource.html#QWaylandResource

    Parameters
    ----------

    resource : Optional[int]
      The address of a 'wl_resource', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.
    """
    #  QWaylandResource::QWaylandResource(wl_resource *resource)
    self._noteCreation(QWaylandResource, lambda: Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN16QWaylandResourceC1EP11wl_resource',
        resource,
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
