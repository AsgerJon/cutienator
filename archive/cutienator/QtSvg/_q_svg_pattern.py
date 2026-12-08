"""
QSvgPattern binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgstructure_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QSvgPattern to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QtSvg, QSvgNode, QSvgStructureNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QRectF, QSize
  from ..QtGui import QImage, QPainter, QTransform
  from . import QSvgExtraStates, QSvgRectF
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QRectF = WAIT['QRectF']
  QSize = WAIT['QSize']
  QSvgExtraStates = WAIT['QSvgExtraStates']
  QSvgRectF = WAIT['QSvgRectF']
  QTransform = WAIT['QTransform']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgPattern(QSvgStructureNode):
  """
  The cute side of Qt's QSvgPattern: a plain Python object standing in front
  of one C++ QSvgPattern.

  It is built on the cute 'QSvgStructureNode', as Qt's QSvgPattern is built
  on Qt's QSvgStructureNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSvgPattern that has a ritual and that Python can
  call so far, 10 names in all: 'drawCommand', 'shouldDrawNode',
  'patternImage', 'type', 'appliedTransform', 'transform', 'rect', 'viewBox',
  'contentUnits', 'calculateAppliedTransform'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's QSvgPattern that Python can
  read are attributes, 6 in all: 'm_appliedTransform', 'm_rect', 'm_viewBox',
  'm_contentUnits', 'm_isRendering', 'm_transform'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgPattern::~QSvgPattern()': the destructor: Python never removes
    a C++ QSvgPattern.
  - Qt's 'QImage QSvgPattern::renderPattern(QSize size, std::pair<qreal,
    qreal> contentScale, const QSvgExtraStates &states)': takes a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ QSvgPattern is created at the first use, not by
    'QSvgPattern(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSvgPattern.
  - Each name of Qt's QSvgPattern that has no cute function yet,
    'renderPattern', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgPattern'

  #  A C++ QSvgPattern Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgPattern'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgPattern, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_appliedTransform = Field()
  m_rect = Field()
  m_viewBox = Field()
  m_contentUnits = Field()
  m_isRendering = Field()
  m_transform = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_appliedTransform.GET
  def _getM_appliedTransform(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform QSvgPattern::m_appliedTransform' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSvgPattern. It keeps this object alive while it
    is held.
    """
    #  reads the data member QTransform QSvgPattern::m_appliedTransform
    address = self.uglySide.call(
        'ritual_get_11QSvgPattern18m_appliedTransform',
    )
    from ..QtGui import QTransform
    return QTransform._cuteInside(address, self)

  @m_rect.GET
  def _getM_rect(self) -> QSvgRectF:
    """
    Reads Qt's data member 'QSvgRectF QSvgPattern::m_rect' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSvgPattern. It keeps this object alive while it is held.
    """
    #  reads the data member QSvgRectF QSvgPattern::m_rect
    address = self.uglySide.call('ritual_get_11QSvgPattern6m_rect')
    from . import QSvgRectF
    return QSvgRectF._cuteInside(address, self)

  @m_viewBox.GET
  def _getM_viewBox(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QSvgPattern::m_viewBox' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSvgPattern. It keeps this object alive while it is held.
    """
    #  reads the data member QRectF QSvgPattern::m_viewBox
    address = self.uglySide.call('ritual_get_11QSvgPattern9m_viewBox')
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_contentUnits.GET
  def _getM_contentUnits(self) -> QtSvg.UnitTypes:
    """
    Reads Qt's data member 'QtSvg::UnitTypes QSvgPattern::m_contentUnits'.
    """
    #  reads the data member QtSvg::UnitTypes QSvgPattern::m_contentUnits
    return QtSvg.UnitTypes(self.uglySide.call(
        'ritual_get_11QSvgPattern14m_contentUnits',
    ))

  @m_isRendering.GET
  def _getM_isRendering(self) -> bool:
    """
    Reads Qt's data member 'bool QSvgPattern::m_isRendering'.
    """
    #  reads the data member bool QSvgPattern::m_isRendering
    return self.uglySide.call('ritual_get_11QSvgPattern13m_isRendering')

  @m_transform.GET
  def _getM_transform(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform QSvgPattern::m_transform' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSvgPattern. It keeps this object alive while it is held.
    """
    #  reads the data member QTransform QSvgPattern::m_transform
    address = self.uglySide.call('ritual_get_11QSvgPattern11m_transform')
    from ..QtGui import QTransform
    return QTransform._cuteInside(address, self)

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def shouldDrawNode(
      self,
      a0: Optional[QPainter],
      a1: QSvgExtraStates,
  ) -> bool:
    """
    Calls Qt's 'bool QSvgPattern::shouldDrawNode(QPainter *a0,
    QSvgExtraStates &a1) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgpattern.html#shouldDrawNode

    Parameters
    ----------

    a0 : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a1 : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QSvgPattern::shouldDrawNode(QPainter *a0, QSvgExtraStates &a1)
    #      const
    ritual = (
        'ritual_ZNK11QSvgPattern14shouldDrawNodeEP8QPainterR15QSvgExtraStat'
        'es')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QSvgPattern14shouldDrawNodeEP8QPainterR15QSvgExt'
          'raStates')
    return self.uglySide.call(
        ritual, self._addressOf(a0), self._addressOf(a1),
    )

  def type(self) -> QSvgNode.Type:
    """
    Calls Qt's 'Type QSvgPattern::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgpattern.html#type

    Returns
    -------

    QSvgNode.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QSvgNode.Type(number)'
      gives.
    """
    #  Type QSvgPattern::type() const
    ritual = 'ritual_ZNK11QSvgPattern4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QSvgPattern4typeEv'
    return QSvgNode.Type(self.uglySide.call(ritual))

  def appliedTransform(self) -> QTransform:
    """
    Calls Qt's 'const QTransform &QSvgPattern::appliedTransform() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgpattern.html#appliedTransform

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  const QTransform &QSvgPattern::appliedTransform() const
    address = self.uglySide.call(
        'ritual_ZNK11QSvgPattern16appliedTransformEv',
    )
    from ..QtGui import QTransform
    return QTransform._cuteOwning(address)

  def transform(self) -> QTransform:
    """
    Calls Qt's 'const QTransform &QSvgPattern::transform() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgpattern.html#transform

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  const QTransform &QSvgPattern::transform() const
    address = self.uglySide.call('ritual_ZNK11QSvgPattern9transformEv')
    from ..QtGui import QTransform
    return QTransform._cuteOwning(address)

  def rect(self) -> QSvgRectF:
    """
    Calls Qt's 'const QSvgRectF &QSvgPattern::rect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgpattern.html#rect

    Returns
    -------

    QSvgRectF
      A new cute QSvgRectF around the copy Qt gave back. Python owns it.
    """
    #  const QSvgRectF &QSvgPattern::rect() const
    address = self.uglySide.call('ritual_ZNK11QSvgPattern4rectEv')
    from . import QSvgRectF
    return QSvgRectF._cuteOwning(address)

  def viewBox(self) -> QRectF:
    """
    Calls Qt's 'const QRectF &QSvgPattern::viewBox() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgpattern.html#viewBox

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  const QRectF &QSvgPattern::viewBox() const
    address = self.uglySide.call('ritual_ZNK11QSvgPattern7viewBoxEv')
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def contentUnits(self) -> QtSvg.UnitTypes:
    """
    Calls Qt's 'QtSvg::UnitTypes QSvgPattern::contentUnits() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgpattern.html#contentUnits

    Returns
    -------

    QtSvg.UnitTypes
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QtSvg.UnitTypes(number)'
      gives.
    """
    #  QtSvg::UnitTypes QSvgPattern::contentUnits() const
    return QtSvg.UnitTypes(self.uglySide.call(
        'ritual_ZNK11QSvgPattern12contentUnitsEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_appliedTransform.SET
  def _setM_appliedTransform(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform QSvgPattern::m_appliedTransform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('m_appliedTransform', value, QTransform)
    #  writes the data member QTransform QSvgPattern::m_appliedTransform
    self.uglySide.call(
        'ritual_set_11QSvgPattern18m_appliedTransform', self._valueOf(value),
    )

  @m_rect.SET
  def _setM_rect(self, value: QSvgRectF) -> None:
    """
    Writes Qt's data member 'QSvgRectF QSvgPattern::m_rect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QSvgRectF
    if not isinstance(value, QSvgRectF):
      raise TypeException('m_rect', value, QSvgRectF)
    #  writes the data member QSvgRectF QSvgPattern::m_rect
    self.uglySide.call(
        'ritual_set_11QSvgPattern6m_rect', self._valueOf(value),
    )

  @m_viewBox.SET
  def _setM_viewBox(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QSvgPattern::m_viewBox'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_viewBox', value, QRectF)
    #  writes the data member QRectF QSvgPattern::m_viewBox
    self.uglySide.call(
        'ritual_set_11QSvgPattern9m_viewBox', self._valueOf(value),
    )

  @m_contentUnits.SET
  def _setM_contentUnits(self, value: QtSvg.UnitTypes) -> None:
    """
    Writes Qt's data member 'QtSvg::UnitTypes QSvgPattern::m_contentUnits'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtSvg.UnitTypes):
      raise TypeException('m_contentUnits', value, QtSvg.UnitTypes)
    #  writes the data member QtSvg::UnitTypes QSvgPattern::m_contentUnits
    self.uglySide.call(
        'ritual_set_11QSvgPattern14m_contentUnits', value.value,
    )

  @m_isRendering.SET
  def _setM_isRendering(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSvgPattern::m_isRendering'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isRendering', value, bool)
    #  writes the data member bool QSvgPattern::m_isRendering
    self.uglySide.call('ritual_set_11QSvgPattern13m_isRendering', value)

  @m_transform.SET
  def _setM_transform(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform QSvgPattern::m_transform'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('m_transform', value, QTransform)
    #  writes the data member QTransform QSvgPattern::m_transform
    self.uglySide.call(
        'ritual_set_11QSvgPattern11m_transform', self._valueOf(value),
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

  @overload(QSvgNode, QSvgRectF, QRectF, QtSvg.UnitTypes, QTransform)
  @overload(NoneType, QSvgRectF, QRectF, QtSvg.UnitTypes, QTransform)
  def __init__(
      self,
      parent: Optional[QSvgNode],
      bounds: QSvgRectF,
      viewBox: QRectF,
      contentUnits: QtSvg.UnitTypes,
      transform: QTransform,
  ) -> None:
    """
    Notes what was given, for Qt's 'QSvgPattern::QSvgPattern(QSvgNode
    *parent, QSvgRectF bounds, QRectF viewBox, QtSvg::UnitTypes contentUnits,
    QTransform transform)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsvgpattern.html#QSvgPattern

    Parameters
    ----------

    parent : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    bounds : QSvgRectF
      Passed on as a value: Qt reads the C++ QSvgRectF, which stays Python's
      own.

    viewBox : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    contentUnits : QtSvg.UnitTypes
      Passed on as its number.

    transform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  QSvgPattern::QSvgPattern(QSvgNode *parent, QSvgRectF bounds, QRectF
    #      viewBox, QtSvg::UnitTypes contentUnits, QTransform transform)
    self._noteCreation(QSvgPattern, lambda: Rituals.callFrom(
        'QtSvg',
        'ritual_ZN11QSvgPatternC1EP8QSvgNode9QSvgRectF6QRectFN5QtSvg9UnitTy'
        'pesE10QTransform',
        self._addressOf(parent), self._valueOf(bounds),
        self._valueOf(viewBox), contentUnits.value, self._valueOf(transform),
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

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def drawCommand(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> None:
    """
    Calls Qt's 'void QSvgPattern::drawCommand(QPainter *a0, QSvgExtraStates
    &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgpattern.html#drawCommand

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgPattern::drawCommand(QPainter *a0, QSvgExtraStates &a1)
    ritual = (
        'ritual_ZN11QSvgPattern11drawCommandEP8QPainterR15QSvgExtraStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QSvgPattern11drawCommandEP8QPainterR15QSvgExtraSt'
          'ates')
    self.uglySide.call(ritual, self._addressOf(p), self._addressOf(states))

  @overload(QPainter, QSvgExtraStates, QSvgNode)
  @overload(QPainter, QSvgExtraStates, NoneType)
  @overload(NoneType, QSvgExtraStates, QSvgNode)
  @overload(NoneType, QSvgExtraStates, NoneType)
  def patternImage(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
      patternElement: Optional[QSvgNode],
  ) -> QImage:
    """
    Calls Qt's 'QImage QSvgPattern::patternImage(QPainter *p, QSvgExtraStates
    &states, const QSvgNode *patternElement)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgpattern.html#patternImage

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    patternElement : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QSvgPattern::patternImage(QPainter *p, QSvgExtraStates &states,
    #      const QSvgNode *patternElement)
    address = self.uglySide.call(
        'ritual_ZN11QSvgPattern12patternImageEP8QPainterR15QSvgExtraStatesP'
        'K8QSvgNode',
        self._addressOf(p), self._addressOf(states),
        self._addressOf(patternElement),
    )
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  @overload(QTransform, QRectF, QSize)
  def calculateAppliedTransform(
      self,
      worldTransform: QTransform,
      peLocalBB: QRectF,
      imageSize: QSize,
  ) -> None:
    """
    Calls Qt's 'void QSvgPattern::calculateAppliedTransform(QTransform
    &worldTransform, QRectF peLocalBB, QSize imageSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgpattern.html#calculateAppliedTransform

    Parameters
    ----------

    worldTransform : QTransform
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    peLocalBB : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    imageSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QSvgPattern::calculateAppliedTransform(QTransform
    #      &worldTransform, QRectF peLocalBB, QSize imageSize)
    self.uglySide.call(
        'ritual_ZN11QSvgPattern25calculateAppliedTransformER10QTransform6QR'
        'ectF5QSize',
        self._addressOf(worldTransform), self._valueOf(peLocalBB),
        self._valueOf(imageSize),
    )

  @staticmethod
  def renderPattern(*__, **_) -> Never:
    """
    Qt's 'QImage QSvgPattern::renderPattern(QSize size, std::pair<qreal,
    qreal> contentScale, const QSvgExtraStates &states)': takes a type Python
    has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QSvgPattern.renderPattern' has no cute function yet. Qt's 'QImage "
        "QSvgPattern::renderPattern(QSize size, std::pair<qreal, qreal> "
        "contentScale, const QSvgExtraStates &states)': takes a type Python "
        "has no way to hand over yet.")
