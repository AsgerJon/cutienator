"""
QSSGRenderItem2D binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderitem2d_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderItem2D to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QSSGRenderNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderItem2D(QSSGRenderNode):
  """
  The cute side of Qt's QSSGRenderItem2D: a plain Python object standing in
  front of one C++ QSSGRenderItem2D.

  It is built on the cute 'QSSGRenderNode', as Qt's QSSGRenderItem2D is built
  on Qt's QSSGRenderNode, and has everything that class has.

  What exists
  -----------

  No function of Qt's QSSGRenderItem2D yet. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QSSGRenderItem2D that Python
  can read are attributes, 2 in all: 'm_rootNode', 'm_frontEndObject'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderItem2D::~QSSGRenderItem2D()': the destructor: Python
    never removes a C++ QSSGRenderItem2D.
  - Qt's 'writes the data member QPointer<QObject>
    QSSGRenderItem2D::m_frontEndObject': a data member of a type Python has
    no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 4 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QSSGRenderItem2D is created at the first use, not by
    'QSSGRenderItem2D(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderItem2D.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderItem2D'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderItem2D, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_rootNode = Field()
  m_frontEndObject = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rootNode.GET
  def _getM_rootNode(self) -> Optional[QSGRootNode]:
    """
    Reads Qt's data member 'QSGRootNode * QSSGRenderItem2D::m_rootNode'.
    """
    #  reads the data member QSGRootNode * QSSGRenderItem2D::m_rootNode
    address = self.uglySide.call('ritual_get_16QSSGRenderItem2D10m_rootNode')
    from ..QtQuick import QSGRootNode
    return QSGRootNode._cuteAt(address)

  @m_frontEndObject.GET
  def _getM_frontEndObject(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QPointer<QObject>
    QSSGRenderItem2D::m_frontEndObject'.
    """
    #  reads the data member QPointer<QObject>
    #      QSSGRenderItem2D::m_frontEndObject
    address = self.uglySide.call(
        'ritual_get_16QSSGRenderItem2D16m_frontEndObject',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rootNode.SET
  def _setM_rootNode(self, value: QSGRootNode) -> None:
    """
    Writes Qt's data member 'QSGRootNode * QSSGRenderItem2D::m_rootNode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QSGRootNode
    if not isinstance(value, (QSGRootNode, NoneType)):
      raise TypeException('m_rootNode', value, QSGRootNode, NoneType)
    #  writes the data member QSGRootNode * QSSGRenderItem2D::m_rootNode
    self.uglySide.call(
        'ritual_set_16QSSGRenderItem2D10m_rootNode',
        self._addressOf(value, 'QSGRootNode'),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGRenderItem2D::QSSGRenderItem2D()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderitem2d.html#QSSGRenderItem2D
    """
    #  QSSGRenderItem2D::QSSGRenderItem2D()
    self._noteCreation(QSSGRenderItem2D, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN16QSSGRenderItem2DC1Ev',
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
