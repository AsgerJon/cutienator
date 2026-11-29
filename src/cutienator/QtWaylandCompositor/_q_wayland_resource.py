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

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QWaylandResource(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWaylandResource: a plain Python object standing in
  front of one C++ QWaylandResource.

  C++ hands a QWaylandResource around as a copy, so every C++
  QWaylandResource behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QWaylandResource yet. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QWaylandResource::qt_qmlMarker_uncreatable()': one of Qt's own
    inner workings.
  - Qt's 'QWaylandResource::QWaylandResource(wl_resource *resource)': names
    'wl_resource', which has no cute class yet.
  - Qt's 'wl_resource *QWaylandResource::resource() const': gives
    'wl_resource', which has no cute class yet.
  - Qt's 'QWaylandResource::~QWaylandResource()': the destructor: Python
    removes its C++ QWaylandResource by it, and has no other use for it.
  - Qt's 'reads the data member wl_resource * QWaylandResource::m_resource':
    gives 'wl_resource', which has no cute class yet.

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
  - Each name of Qt's QWaylandResource that has no cute function yet,
    'resource', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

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
    self._noteCreation(QWaylandResource, lambda: Rituals.call(
        'ritual_ZN16QWaylandResourceC1Ev',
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
    self._noteCreation(QWaylandResource, lambda: Rituals.call(
        'ritual_ZN16QWaylandResourceC1ERKS_', self._valueOf(other),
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
  def resource(*__, **_) -> Never:
    """
    Qt's 'wl_resource *QWaylandResource::resource() const': gives
    'wl_resource', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QWaylandResource.resource' has no cute function yet. Qt's "
        "'wl_resource *QWaylandResource::resource() const': gives "
        "'wl_resource', which has no cute class yet.")
