"""
Qt3DRender::Render::SegmentsVisitor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/segmentsvisitor_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::Render::SegmentsVisitor to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QVector3D
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class SegmentsVisitor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::SegmentsVisitor: a plain Python
  object standing in front of one C++ Qt3DRender::Render::SegmentsVisitor.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::SegmentsVisitor that has a
  ritual and that Python can call so far, 2 names in all: 'apply', 'visit'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's Qt3DRender::Render::SegmentsVisitor that Python can read are
  attributes, 2 in all: 'm_manager', 'm_nodeId'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::SegmentsVisitor::~SegmentsVisitor()': the
    destructor: Python never removes a C++
    Qt3DRender::Render::SegmentsVisitor.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::SegmentsVisitor is created at the first use,
    not by 'Qt3DRender::Render::SegmentsVisitor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::SegmentsVisitor.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::SegmentsVisitor'

  #  A C++ Qt3DRender::Render::SegmentsVisitor Python makes is of a C++ class
  #  of ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Render_SegmentsVisitor'

  #  The functions Qt calls itself that Qt3DRender::Render::SegmentsVisitor
  #  is the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'visit': (
          ('_ZN10Qt3DRender6Render15SegmentsVisitor5visitEjRK9QVector3DjS4_',
           ('nothing', 'nothing', ''),
           (
               ('unsigned int', 'number', ''),
               ('address', 'value', 'QtGui:QVector3D'),
               ('unsigned int', 'number', ''),
               ('address', 'value', 'QtGui:QVector3D'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::SegmentsVisitor, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_manager = Field()
  m_nodeId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.GET
  def _getM_manager(self) -> Optional[Qt3DRender.Render.NodeManagers]:
    """
    Reads Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::Render::SegmentsVisitor::m_manager'.
    """
    #  reads the data member NodeManagers *
    #      Qt3DRender::Render::SegmentsVisitor::m_manager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render15SegmentsVisitor9m_manager',
    )
    return Qt3DRender.Render.NodeManagers._cuteAt(address)

  @m_nodeId.GET
  def _getM_nodeId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::SegmentsVisitor::m_nodeId' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::SegmentsVisitor. It keeps this object alive while it
    is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::SegmentsVisitor::m_nodeId
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render15SegmentsVisitor8m_nodeId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.SET
  def _setM_manager(self, value: Qt3DRender.Render.NodeManagers) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::Render::SegmentsVisitor::m_manager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.NodeManagers, NoneType)):
      raise TypeException(
          'm_manager', value, Qt3DRender.Render.NodeManagers, NoneType)
    #  writes the data member NodeManagers *
    #      Qt3DRender::Render::SegmentsVisitor::m_manager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render15SegmentsVisitor9m_manager',
        self._addressOf(value),
    )

  @m_nodeId.SET
  def _setM_nodeId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::SegmentsVisitor::m_nodeId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_nodeId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::SegmentsVisitor::m_nodeId
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render15SegmentsVisitor8m_nodeId',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['Qt3DRender.Render.NodeManagers'])
  @overload(NoneType)
  def __init__(
      self,
      manager: Optional[Qt3DRender.Render.NodeManagers],
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::SegmentsVisitor::SegmentsVisitor(NodeManagers
    *manager)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-segmentsvisitor.html

    Parameters
    ----------

    manager : Optional[Qt3DRender.Render.NodeManagers]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Qt3DRender::Render::SegmentsVisitor::SegmentsVisitor(NodeManagers
    #      *manager)
    self._noteCreation(SegmentsVisitor, lambda: Rituals.call(
        'ritual_ZN10Qt3DRender6Render15SegmentsVisitorC1EPNS0_12NodeManager'
        'sE',
        self._addressOf(manager),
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

  @overload(WAIT['Qt3DCore.QEntity'])
  @overload(NoneType)
  def apply(self, entity: Optional[Qt3DCore.QEntity]) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::SegmentsVisitor::apply(const
    Qt3DCore::QEntity *entity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-segmentsvisitor.html#apply

    Parameters
    ----------

    entity : Optional[Qt3DCore.QEntity]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Render::SegmentsVisitor::apply(const
    #      Qt3DCore::QEntity *entity)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render15SegmentsVisitor5applyEPKN8Qt3DCore7Q'
        'EntityE',
        self._addressOf(entity),
    )

  @overload(
      WAIT['Qt3DRender.Render.GeometryRenderer'], WAIT['Qt3DCore.QNodeId'],
  )
  @overload(NoneType, WAIT['Qt3DCore.QNodeId'])
  def apply(
      self,
      renderer: Optional[Qt3DRender.Render.GeometryRenderer],
      id: Qt3DCore.QNodeId,
  ) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::SegmentsVisitor::apply(const
    GeometryRenderer *renderer, const Qt3DCore::QNodeId id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-segmentsvisitor.html#apply

    Parameters
    ----------

    renderer : Optional[Qt3DRender.Render.GeometryRenderer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::SegmentsVisitor::apply(const GeometryRenderer
    #      *renderer, const Qt3DCore::QNodeId id)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render15SegmentsVisitor5applyEPKNS0_16Geomet'
        'ryRendererEN8Qt3DCore7QNodeIdE',
        self._addressOf(renderer), self._valueOf(id),
    )

  @overload(WAIT['Qt3DRender.Render.PickingProxy'], WAIT['Qt3DCore.QNodeId'])
  def apply(
      self,
      proxy: Optional[Qt3DRender.Render.PickingProxy],
      id: Qt3DCore.QNodeId,
  ) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::SegmentsVisitor::apply(const
    PickingProxy *proxy, const Qt3DCore::QNodeId id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-segmentsvisitor.html#apply

    Parameters
    ----------

    proxy : Optional[Qt3DRender.Render.PickingProxy]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::SegmentsVisitor::apply(const PickingProxy
    #      *proxy, const Qt3DCore::QNodeId id)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render15SegmentsVisitor5applyEPKNS0_12Pickin'
        'gProxyEN8Qt3DCore7QNodeIdE',
        self._addressOf(proxy), self._valueOf(id),
    )

  @overload(int, QVector3D, int, QVector3D)
  def visit(self, andx: int, a: QVector3D, bndx: int, b: QVector3D) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::SegmentsVisitor::visit(uint andx,
    const Vector3D &a, uint bndx, const Vector3D &b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-segmentsvisitor.html#visit

    Parameters
    ----------

    andx : int
      Passed on as it is.

    a : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    bndx : int
      Passed on as it is.

    b : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void Qt3DRender::Render::SegmentsVisitor::visit(uint andx, const
    #      Vector3D &a, uint bndx, const Vector3D &b)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render15SegmentsVisitor5visitEjRK9QVector3Dj'
        'S4_',
        andx, self._valueOf(a), bndx, self._valueOf(b),
    )
