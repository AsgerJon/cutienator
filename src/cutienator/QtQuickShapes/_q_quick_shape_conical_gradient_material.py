"""
QQuickShapeConicalGradientMaterial binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshapegenericrenderer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickShapeConicalGradientMaterial to be private: it declares the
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
from ..QtQuick import QSGRendererInterface

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickShapeGenericStrokeFillNode
  from ..QtQuick import QSGMaterial, QSGMaterialShader, QSGMaterialType
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickShapeGenericStrokeFillNode = WAIT['QQuickShapeGenericStrokeFillNode']
  QSGMaterial = WAIT['QSGMaterial']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickShapeConicalGradientMaterial(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickShapeConicalGradientMaterial: a plain Python
  object standing in front of one C++ QQuickShapeConicalGradientMaterial.

  What exists
  -----------

  Every function of Qt's QQuickShapeConicalGradientMaterial that has a ritual
  and that Python can call so far, 4 names in all: 'type', 'compare',
  'createShader', 'node'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickShapeConicalGradientMaterial
  that Python can read are attributes, 1 in all: 'm_node'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQuickShapeConicalGradientMaterial is created at the first use,
    not by 'QQuickShapeConicalGradientMaterial(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickShapeConicalGradientMaterial.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickShapeConicalGradientMaterial'

  #  What C++ makes a QQuickShapeConicalGradientMaterial of, unasked, where a
  #  QQuickShapeConicalGradientMaterial is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQuickShapeConicalGradientMaterial is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QQuickShapeGenericStrokeFillNode',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickShapeConicalGradientMaterial, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_node = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_node.GET
  def _getM_node(self) -> Optional[QQuickShapeGenericStrokeFillNode]:
    """
    Reads Qt's data member 'QQuickShapeGenericStrokeFillNode *
    QQuickShapeConicalGradientMaterial::m_node'.
    """
    #  reads the data member QQuickShapeGenericStrokeFillNode *
    #      QQuickShapeConicalGradientMaterial::m_node
    address = self.uglySide.call(
        'ritual_get_34QQuickShapeConicalGradientMaterial6m_node',
    )
    from . import QQuickShapeGenericStrokeFillNode
    return QQuickShapeGenericStrokeFillNode._cuteAt(address)

  def type(self) -> Optional[QSGMaterialType]:
    """
    Calls Qt's 'QSGMaterialType *QQuickShapeConicalGradientMaterial::type()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapeconicalgradientmaterial.html#type

    Returns
    -------

    Optional[QSGMaterialType]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGMaterialType *QQuickShapeConicalGradientMaterial::type() const
    ritual = 'ritual_ZNK34QQuickShapeConicalGradientMaterial4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK34QQuickShapeConicalGradientMaterial4typeEv'
    address = self.uglySide.call(ritual)
    from ..QtQuick import QSGMaterialType
    return QSGMaterialType._cuteAt(address)

  @overload(QSGMaterial)
  @overload(NoneType)
  def compare(self, other: Optional[QSGMaterial]) -> int:
    """
    Calls Qt's 'int QQuickShapeConicalGradientMaterial::compare(const
    QSGMaterial *other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapeconicalgradientmaterial.html#compare

    Parameters
    ----------

    other : Optional[QSGMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int QQuickShapeConicalGradientMaterial::compare(const QSGMaterial
    #      *other) const
    ritual = (
        'ritual_ZNK34QQuickShapeConicalGradientMaterial7compareEPK11QSGMate'
        'rial')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK34QQuickShapeConicalGradientMaterial7compareEPK11Q'
          'SGMaterial')
    return self.uglySide.call(ritual, self._addressOf(other))

  @overload(QSGRendererInterface.RenderMode)
  def createShader(
      self,
      renderMode: QSGRendererInterface.RenderMode,
  ) -> Optional[QSGMaterialShader]:
    """
    Calls Qt's 'QSGMaterialShader
    *QQuickShapeConicalGradientMaterial::createShader(QSGRendererInterface::
    RenderMode renderMode) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapeconicalgradientmaterial.html

    Parameters
    ----------

    renderMode : QSGRendererInterface.RenderMode
      Passed on as its number.

    Returns
    -------

    Optional[QSGMaterialShader]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGMaterialShader *QQuickShapeConicalGradientMaterial::createShader(
    #      QSGRendererInterface::RenderMode renderMode) const
    ritual = (
        'ritual_ZNK34QQuickShapeConicalGradientMaterial12createShaderEN20QS'
        'GRendererInterface10RenderModeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK34QQuickShapeConicalGradientMaterial12createShader'
          'EN20QSGRendererInterface10RenderModeE')
    address = self.uglySide.call(ritual, renderMode.value)
    from ..QtQuick import QSGMaterialShader
    return QSGMaterialShader._cuteAt(address)

  def node(self) -> Optional[QQuickShapeGenericStrokeFillNode]:
    """
    Calls Qt's 'QQuickShapeGenericStrokeFillNode
    *QQuickShapeConicalGradientMaterial::node() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapeconicalgradientmaterial.html#node

    Returns
    -------

    Optional[QQuickShapeGenericStrokeFillNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickShapeGenericStrokeFillNode
    #      *QQuickShapeConicalGradientMaterial::node() const
    address = self.uglySide.call(
        'ritual_ZNK34QQuickShapeConicalGradientMaterial4nodeEv',
    )
    from . import QQuickShapeGenericStrokeFillNode
    return QQuickShapeGenericStrokeFillNode._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_node.SET
  def _setM_node(self, value: QQuickShapeGenericStrokeFillNode) -> None:
    """
    Writes Qt's data member 'QQuickShapeGenericStrokeFillNode *
    QQuickShapeConicalGradientMaterial::m_node'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickShapeGenericStrokeFillNode
    if not isinstance(value, (QQuickShapeGenericStrokeFillNode, NoneType)):
      raise TypeException(
          'm_node', value, QQuickShapeGenericStrokeFillNode, NoneType)
    #  writes the data member QQuickShapeGenericStrokeFillNode *
    #      QQuickShapeConicalGradientMaterial::m_node
    self.uglySide.call(
        'ritual_set_34QQuickShapeConicalGradientMaterial6m_node',
        self._addressOf(value),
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

  @overload(QQuickShapeGenericStrokeFillNode)
  @overload(NoneType)
  def __init__(
      self,
      node: Optional[QQuickShapeGenericStrokeFillNode],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuickShapeConicalGradientMaterial::QQuickShapeConicalGradientMaterial(
    QQuickShapeGenericStrokeFillNode *node)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapeconicalgradientmaterial.html

    Parameters
    ----------

    node : Optional[QQuickShapeGenericStrokeFillNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuickShapeConicalGradientMaterial::
    #      QQuickShapeConicalGradientMaterial(
    #      QQuickShapeGenericStrokeFillNode *node)
    self._noteCreation(
        QQuickShapeConicalGradientMaterial, lambda: Rituals.callFrom(
            'QtQuickShapes',
            'ritual_ZN34QQuickShapeConicalGradientMaterialC1EP32QQuickShape'
            'GenericStrokeFillNode',
            self._addressOf(node),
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
