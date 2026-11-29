"""
Qt3DRender::Render::PointsVisitor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/pointsvisitor_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::PointsVisitor to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QVector3D
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class PointsVisitor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::PointsVisitor: a plain Python
  object standing in front of one C++ Qt3DRender::Render::PointsVisitor.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::PointsVisitor that has a ritual
  and that Python can call so far, 1 name in all: 'visit'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::Render::PointsVisitor that Python can read are attributes, 2 in
  all: 'm_manager', 'm_nodeId'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::PointsVisitor::~PointsVisitor()': the
    destructor: Python never removes a C++ Qt3DRender::Render::PointsVisitor.

  What has no ritual
  ------------------

  3 of the 6 functions Qt declares: 2 leans on 'Qt3DRender; 1 Qt's library
  has no name for it, and its code in Qt's source does not compile apart from
  its file.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::PointsVisitor is created at the first use,
    not by 'Qt3DRender::Render::PointsVisitor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::PointsVisitor.
  - Each name of Qt's Qt3DRender::Render::PointsVisitor that has no cute
    function yet, 'apply', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::PointsVisitor'

  #  A C++ Qt3DRender::Render::PointsVisitor Python makes is of a C++ class
  #  of ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Render_PointsVisitor'

  #  The functions Qt calls itself that Qt3DRender::Render::PointsVisitor is
  #  the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'visit': (
          ('_ZN10Qt3DRender6Render13PointsVisitor5visitEjRK9QVector3D',
           ('nothing', 'nothing', ''),
           (
               ('unsigned int', 'number', ''),
               ('address', 'value', 'QtGui:QVector3D'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::PointsVisitor, each read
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
    Qt3DRender::Render::PointsVisitor::m_manager'.
    """
    #  reads the data member NodeManagers *
    #      Qt3DRender::Render::PointsVisitor::m_manager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render13PointsVisitor9m_manager',
    )
    return Qt3DRender.Render.NodeManagers._cuteAt(address)

  @m_nodeId.GET
  def _getM_nodeId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::PointsVisitor::m_nodeId' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::PointsVisitor. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::PointsVisitor::m_nodeId
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render13PointsVisitor8m_nodeId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.SET
  def _setM_manager(self, value: Qt3DRender.Render.NodeManagers) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::Render::PointsVisitor::m_manager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.NodeManagers, NoneType)):
      raise TypeException(
          'm_manager', value, Qt3DRender.Render.NodeManagers, NoneType)
    #  writes the data member NodeManagers *
    #      Qt3DRender::Render::PointsVisitor::m_manager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render13PointsVisitor9m_manager',
        self._addressOf(value),
    )

  @m_nodeId.SET
  def _setM_nodeId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::PointsVisitor::m_nodeId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_nodeId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::PointsVisitor::m_nodeId
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render13PointsVisitor8m_nodeId',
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
    'Qt3DRender::Render::PointsVisitor::PointsVisitor(NodeManagers
    *manager)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pointsvisitor.html#PointsVisitor

    Parameters
    ----------

    manager : Optional[Qt3DRender.Render.NodeManagers]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Qt3DRender::Render::PointsVisitor::PointsVisitor(NodeManagers
    #      *manager)
    self._noteCreation(PointsVisitor, lambda: Rituals.call(
        'ritual_ZN10Qt3DRender6Render13PointsVisitorC1EPNS0_12NodeManagersE',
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

  @overload(int, QVector3D)
  def visit(self, ndx: int, c: QVector3D) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::PointsVisitor::visit(uint ndx, const
    Vector3D &c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pointsvisitor.html#visit

    Parameters
    ----------

    ndx : int
      Passed on as it is.

    c : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void Qt3DRender::Render::PointsVisitor::visit(uint ndx, const Vector3D
    #      &c)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render13PointsVisitor5visitEjRK9QVector3D',
        ndx, self._valueOf(c),
    )

  @staticmethod
  def apply(*__, **_) -> Never:
    """
    - Qt's 'void Qt3DRender::Render::PointsVisitor::apply(const PickingProxy
      *proxy, const Qt3DCore::QNodeId id)': Qt's library has no name for it,
      and its code in Qt's source does not compile apart from its file: use
      of undeclared identifier 'VertexExecutor'.
    - Qt's 'void Qt3DRender::Render::PointsVisitor::apply(const
      Qt3DCore::QEntity *entity)': leans on
      'Qt3DRender::Render::BufferManager*
      Qt3DRender::Render::NodeManagers::manager<Qt3DRender::Render::Buffer,
      Qt3DRender::Render::BufferManager>() const', which Qt's source does not
      mark for use from outside Qt and has no code for that could be taken.
    - Qt's 'void Qt3DRender::Render::PointsVisitor::apply(const
      GeometryRenderer *renderer, const Qt3DCore::QNodeId id)': leans on
      'Qt3DRender::Render::BufferManager*
      Qt3DRender::Render::NodeManagers::manager<Qt3DRender::Render::Buffer,
      Qt3DRender::Render::BufferManager>() const', which Qt's source does not
      mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.PointsVisitor.apply' has no cute function yet. "
        "Qt's 'void Qt3DRender::Render::PointsVisitor::apply(const "
        "PickingProxy *proxy, const Qt3DCore::QNodeId id)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'VertexExecutor'. Qt's 'void "
        "Qt3DRender::Render::PointsVisitor::apply(const Qt3DCore::QEntity "
        "*entity)': leans on 'Qt3DRender::Render::BufferManager* "
        "Qt3DRender::Render::NodeManagers::manager<Qt3DRender::Render::Buffe"
        "r, Qt3DRender::Render::BufferManager>() const', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken. Qt's 'void "
        "Qt3DRender::Render::PointsVisitor::apply(const GeometryRenderer "
        "*renderer, const Qt3DCore::QNodeId id)': leans on "
        "'Qt3DRender::Render::BufferManager* "
        "Qt3DRender::Render::NodeManagers::manager<Qt3DRender::Render::Buffe"
        "r, Qt3DRender::Render::BufferManager>() const', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")
