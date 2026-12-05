"""
Qt3DRender::Render::GeometryFunctorResult binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/geometryrenderer_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::Render::GeometryFunctorResult to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class GeometryFunctorResult(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::GeometryFunctorResult: a plain
  Python object standing in front of one C++
  Qt3DRender::Render::GeometryFunctorResult.

  C++ hands a Qt3DRender::Render::GeometryFunctorResult around as a copy, so
  every C++ Qt3DRender::Render::GeometryFunctorResult behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::Render::GeometryFunctorResult yet. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::Render::GeometryFunctorResult that Python can read are
  attributes, 2 in all: 'geometry', 'status'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DRender::Render::GeometryFunctorResult::~GeometryFunctorResult()':
    the destructor: Python removes its C++
    Qt3DRender::Render::GeometryFunctorResult by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::GeometryFunctorResult is created at the first
    use, not by 'Qt3DRender::Render::GeometryFunctorResult(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::GeometryFunctorResult back gives
    a copy the ritual made for Python, in a new cute
    Qt3DRender::Render::GeometryFunctorResult.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::GeometryFunctorResult'

  #  Qt's '~Qt3DRender::Render::GeometryFunctorResult()'. Naming it makes
  #  this a value class: Python owns every C++
  #  Qt3DRender::Render::GeometryFunctorResult behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN10Qt3DRender6Render21GeometryFunctorResultD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::GeometryFunctorResult, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  geometry = Field()
  status = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @geometry.GET
  def _getGeometry(self) -> Optional[Qt3DCore.QGeometry]:
    """
    Reads Qt's data member 'Qt3DCore::QGeometry *
    Qt3DRender::Render::GeometryFunctorResult::geometry'.
    """
    #  reads the data member Qt3DCore::QGeometry *
    #      Qt3DRender::Render::GeometryFunctorResult::geometry
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render21GeometryFunctorResult8geometry',
    )
    return Qt3DCore.QGeometry._cuteAt(address)

  @status.GET
  def _getStatus(self) -> Qt3DRender.QMesh.Status:
    """
    Reads Qt's data member 'Qt3DRender::QMesh::Status
    Qt3DRender::Render::GeometryFunctorResult::status'.
    """
    #  reads the data member QMesh::Status
    #      Qt3DRender::Render::GeometryFunctorResult::status
    return Qt3DRender.QMesh.Status(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render21GeometryFunctorResult6status',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @geometry.SET
  def _setGeometry(self, value: Qt3DCore.QGeometry) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QGeometry *
    Qt3DRender::Render::GeometryFunctorResult::geometry'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QGeometry, NoneType)):
      raise TypeException('geometry', value, Qt3DCore.QGeometry, NoneType)
    #  writes the data member Qt3DCore::QGeometry *
    #      Qt3DRender::Render::GeometryFunctorResult::geometry
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render21GeometryFunctorResult8geometry',
        self._addressOf(value),
    )

  @status.SET
  def _setStatus(self, value: Qt3DRender.QMesh.Status) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QMesh::Status
    Qt3DRender::Render::GeometryFunctorResult::status'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QMesh.Status):
      raise TypeException('status', value, Qt3DRender.QMesh.Status)
    #  writes the data member QMesh::Status
    #      Qt3DRender::Render::GeometryFunctorResult::status
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render21GeometryFunctorResult6status',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> GeometryFunctorResult:
    """
    Gives a new Qt3DRender::Render::GeometryFunctorResult made by Qt's copy
    constructor: a C++ Qt3DRender::Render::GeometryFunctorResult of its own,
    which Python owns, holding what this one holds.
    """
    return GeometryFunctorResult(self)

  def __deepcopy__(self, memo: dict) -> GeometryFunctorResult:
    """As '__copy__': C++ copies a Qt3DRender::Render::GeometryFunctorResult whole."""
    return GeometryFunctorResult(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::GeometryFunctorResult::GeometryFunctorResult()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-geometryfunctorresult.html
    """
    #  Qt3DRender::Render::GeometryFunctorResult::GeometryFunctorResult()
    self._noteCreation(GeometryFunctorResult, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render21GeometryFunctorResultC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: GeometryFunctorResult) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::GeometryFunctorResult::GeometryFunctorResult(const
    Qt3DRender::Render::GeometryFunctorResult &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-geometryfunctorresult.html

    Parameters
    ----------

    other : GeometryFunctorResult
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::GeometryFunctorResult, which stays Python's own.
    """
    #  Qt3DRender::Render::GeometryFunctorResult::GeometryFunctorResult(const
    #      Qt3DRender::Render::GeometryFunctorResult &other)
    self._noteCreation(GeometryFunctorResult, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render21GeometryFunctorResultC1ERKS1_',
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
