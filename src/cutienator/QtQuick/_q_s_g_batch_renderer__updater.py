"""
QSGBatchRenderer::Updater binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGBatchRenderer::Updater to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QSGBatchRenderer, QSGNodeUpdater

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QMatrix4x4
  from . import QSGNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMatrix4x4 = WAIT['QMatrix4x4']
  QSGNode = WAIT['QSGNode']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Updater(QSGNodeUpdater):
  """
  The cute side of Qt's QSGBatchRenderer::Updater: a plain Python object
  standing in front of one C++ QSGBatchRenderer::Updater.

  It is built on the cute 'QSGNodeUpdater', as Qt's QSGBatchRenderer::Updater
  is built on Qt's QSGNodeUpdater, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGBatchRenderer::Updater that has a ritual and that
  Python can call so far, 7 names in all: 'visitOpacityNode',
  'visitTransformNode', 'visitGeometryNode', 'visitClipNode',
  'updateRootTransforms', 'updateStates', 'visitNode'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QSGBatchRenderer::Updater that Python can read are
  attributes, 5 in all: 'renderer', 'm_added', 'm_transformChange',
  'm_opacityChange', 'm_identityMatrix'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  3 of the 10 functions Qt declares: 2 cannot be called and cannot be called
  through the meta-object and cannot be copied; 1 leans on 'vtable for
  QSGBatchRenderer.

  What to expect
  --------------

  - The C++ QSGBatchRenderer::Updater is created at the first use, not by
    'QSGBatchRenderer::Updater(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGBatchRenderer::Updater.
  - Each name of Qt's QSGBatchRenderer::Updater that has no cute function
    yet, '__init__', 'registerWithParentRoot', holds a function that raises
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
  __qt_class__ = 'QSGBatchRenderer::Updater'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGBatchRenderer::Updater, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  renderer = Field()
  m_added = Field()
  m_transformChange = Field()
  m_opacityChange = Field()
  m_identityMatrix = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @renderer.GET
  def _getRenderer(self) -> Optional[QSGBatchRenderer.Renderer]:
    """
    Reads Qt's data member 'QSGBatchRenderer::Renderer *
    QSGBatchRenderer::Updater::renderer'.
    """
    #  reads the data member Renderer * QSGBatchRenderer::Updater::renderer
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer7Updater8renderer',
    )
    return QSGBatchRenderer.Renderer._cuteAt(address)

  @m_added.GET
  def _getM_added(self) -> int:
    """
    Reads Qt's data member 'int QSGBatchRenderer::Updater::m_added'.
    """
    #  reads the data member int QSGBatchRenderer::Updater::m_added
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer7Updater7m_added',
    )

  @m_transformChange.GET
  def _getM_transformChange(self) -> int:
    """
    Reads Qt's data member 'int
    QSGBatchRenderer::Updater::m_transformChange'.
    """
    #  reads the data member int QSGBatchRenderer::Updater::m_transformChange
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer7Updater17m_transformChange',
    )

  @m_opacityChange.GET
  def _getM_opacityChange(self) -> int:
    """
    Reads Qt's data member 'int QSGBatchRenderer::Updater::m_opacityChange'.
    """
    #  reads the data member int QSGBatchRenderer::Updater::m_opacityChange
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer7Updater15m_opacityChange',
    )

  @m_identityMatrix.GET
  def _getM_identityMatrix(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4
    QSGBatchRenderer::Updater::m_identityMatrix' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGBatchRenderer::Updater. It keeps this object alive while it is held.
    """
    #  reads the data member QMatrix4x4
    #      QSGBatchRenderer::Updater::m_identityMatrix
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer7Updater16m_identityMatrix',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @renderer.SET
  def _setRenderer(self, value: QSGBatchRenderer.Renderer) -> None:
    """
    Writes Qt's data member 'QSGBatchRenderer::Renderer *
    QSGBatchRenderer::Updater::renderer'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QSGBatchRenderer.Renderer, NoneType)):
      raise TypeException(
          'renderer', value, QSGBatchRenderer.Renderer, NoneType)
    #  writes the data member Renderer * QSGBatchRenderer::Updater::renderer
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer7Updater8renderer',
        self._addressOf(value),
    )

  @m_added.SET
  def _setM_added(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGBatchRenderer::Updater::m_added'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_added', value, int)
    #  writes the data member int QSGBatchRenderer::Updater::m_added
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer7Updater7m_added', value,
    )

  @m_transformChange.SET
  def _setM_transformChange(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSGBatchRenderer::Updater::m_transformChange'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_transformChange', value, int)
    #  writes the data member int
    #      QSGBatchRenderer::Updater::m_transformChange
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer7Updater17m_transformChange', value,
    )

  @m_opacityChange.SET
  def _setM_opacityChange(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGBatchRenderer::Updater::m_opacityChange'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_opacityChange', value, int)
    #  writes the data member int QSGBatchRenderer::Updater::m_opacityChange
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer7Updater15m_opacityChange', value,
    )

  @m_identityMatrix.SET
  def _setM_identityMatrix(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4
    QSGBatchRenderer::Updater::m_identityMatrix'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('m_identityMatrix', value, QMatrix4x4)
    #  writes the data member QMatrix4x4
    #      QSGBatchRenderer::Updater::m_identityMatrix
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer7Updater16m_identityMatrix',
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QSGBatchRenderer::Updater::Updater(Renderer *r)': leans on 'vtable
    for QSGBatchRenderer::Updater', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSGBatchRenderer.Updater.__init__' has no cute function yet. Qt's "
        "'QSGBatchRenderer::Updater::Updater(Renderer *r)': leans on "
        "'vtable for QSGBatchRenderer::Updater', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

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

  @overload(WAIT['QSGBatchRenderer.Node'])
  @overload(NoneType)
  def visitOpacityNode(self, n: Optional[QSGBatchRenderer.Node]) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Updater::visitOpacityNode(Node *n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-updater.html#visitOpacityNode

    Parameters
    ----------

    n : Optional[QSGBatchRenderer.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Updater::visitOpacityNode(Node *n)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer7Updater16visitOpacityNodeEPNS_4NodeE',
        self._addressOf(n),
    )

  @overload(WAIT['QSGBatchRenderer.Node'])
  @overload(NoneType)
  def visitTransformNode(self, n: Optional[QSGBatchRenderer.Node]) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Updater::visitTransformNode(Node *n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-updater.html#visitTransformNode

    Parameters
    ----------

    n : Optional[QSGBatchRenderer.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Updater::visitTransformNode(Node *n)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer7Updater18visitTransformNodeEPNS_4NodeE',
        self._addressOf(n),
    )

  @overload(WAIT['QSGBatchRenderer.Node'])
  @overload(NoneType)
  def visitGeometryNode(self, n: Optional[QSGBatchRenderer.Node]) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Updater::visitGeometryNode(Node *n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-updater.html#visitGeometryNode

    Parameters
    ----------

    n : Optional[QSGBatchRenderer.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Updater::visitGeometryNode(Node *n)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer7Updater17visitGeometryNodeEPNS_4NodeE',
        self._addressOf(n),
    )

  @overload(WAIT['QSGBatchRenderer.Node'])
  @overload(NoneType)
  def visitClipNode(self, n: Optional[QSGBatchRenderer.Node]) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Updater::visitClipNode(Node *n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-updater.html#visitClipNode

    Parameters
    ----------

    n : Optional[QSGBatchRenderer.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Updater::visitClipNode(Node *n)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer7Updater13visitClipNodeEPNS_4NodeE',
        self._addressOf(n),
    )

  @overload(
      WAIT['QSGBatchRenderer.Node'], WAIT['QSGBatchRenderer.Node'],
      QMatrix4x4,
  )
  @overload(WAIT['QSGBatchRenderer.Node'], NoneType, QMatrix4x4)
  @overload(NoneType, WAIT['QSGBatchRenderer.Node'], QMatrix4x4)
  @overload(NoneType, NoneType, QMatrix4x4)
  def updateRootTransforms(
      self,
      n: Optional[QSGBatchRenderer.Node],
      root: Optional[QSGBatchRenderer.Node],
      combined: QMatrix4x4,
  ) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Updater::updateRootTransforms(Node *n,
    Node *root, const QMatrix4x4 &combined)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-updater.html#updateRootTransforms

    Parameters
    ----------

    n : Optional[QSGBatchRenderer.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    root : Optional[QSGBatchRenderer.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    combined : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.
    """
    #  void QSGBatchRenderer::Updater::updateRootTransforms(Node *n, Node
    #      *root, const QMatrix4x4 &combined)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer7Updater20updateRootTransformsEPNS_4Nod'
        'eES2_RK10QMatrix4x4',
        self._addressOf(n), self._addressOf(root), self._valueOf(combined),
    )

  @overload(QSGNode)
  @overload(NoneType)
  def updateStates(self, n: Optional[QSGNode]) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Updater::updateStates(QSGNode *n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-updater.html#updateStates

    Parameters
    ----------

    n : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Updater::updateStates(QSGNode *n)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer7Updater12updateStatesEP7QSGNode',
        self._addressOf(n, 'QSGNode'),
    )

  @overload(WAIT['QSGBatchRenderer.Node'])
  @overload(NoneType)
  def visitNode(self, n: Optional[QSGBatchRenderer.Node]) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Updater::visitNode(Node *n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-updater.html#visitNode

    Parameters
    ----------

    n : Optional[QSGBatchRenderer.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Updater::visitNode(Node *n)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer7Updater9visitNodeEPNS_4NodeE',
        self._addressOf(n),
    )

  @staticmethod
  def registerWithParentRoot(*__, **_) -> Never:
    """
    Qt's 'void QSGBatchRenderer::Updater::registerWithParentRoot(QSGNode
    *subRoot, QSGNode *parentRoot)': cannot be called and cannot be called
    through the meta-object and cannot be copied: no header file has its
    code, Qt's source does not mark it or its class for use from outside Qt
    or writes it 'inline' or nowhere, and it is no signal, slot or invokable
    function giving back nothing, of a class built on QObject, and Qt's
    source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QSGBatchRenderer.Updater.registerWithParentRoot' has no cute "
        "function yet. Qt's 'void "
        "QSGBatchRenderer::Updater::registerWithParentRoot(QSGNode "
        "*subRoot, QSGNode *parentRoot)': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")
