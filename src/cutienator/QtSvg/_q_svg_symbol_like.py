"""
QSvgSymbolLike binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgstructure_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QSvgSymbolLike to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags, CuteNum, WAIT
from ..occult import Rituals
from . import QSvgNode, QSvgStructureNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF, QRectF
  from ..QtGui import QPainter, QTransform
  from . import QSvgExtraStates
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QPointF = WAIT['QPointF']
  QRectF = WAIT['QRectF']
  QSvgExtraStates = WAIT['QSvgExtraStates']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgSymbolLike(QSvgStructureNode):
  """
  The cute side of Qt's QSvgSymbolLike: a plain Python object standing in
  front of one C++ QSvgSymbolLike.

  It is built on the cute 'QSvgStructureNode', as Qt's QSvgSymbolLike is
  built on Qt's QSvgStructureNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSvgSymbolLike that has a ritual and that Python can
  call so far, 11 names in all: 'drawCommand', 'decoratedInternalBounds',
  'requiresGroupRendering', 'viewBox', 'rect', 'refP',
  'aspectRatioTransform', 'clipRect', 'overflow', 'preserveAspectRatios',
  'setPainterToRectAndAdjustment'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QSvgSymbolLike that Python can read
  are attributes, 5 in all: 'm_rect', 'm_viewBox', 'm_refP',
  'm_pAspectRatios', 'm_overflow'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgSymbolLike::~QSvgSymbolLike()': the destructor: Python never
    removes a C++ QSvgSymbolLike.

  What to expect
  --------------

  - The C++ QSvgSymbolLike is created at the first use, not by
    'QSvgSymbolLike(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSvgSymbolLike.
  """

  #  The enums Qt writes inside QSvgSymbolLike, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Overflow(CuteNum, scoped=True):
    """
    The enum 'QSvgSymbolLike::Overflow' of Qt, with the 4 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Visible = Kee[int](0)
    Hidden = Kee[int](1)
    Scroll = Kee[int](0)
    Auto = Kee[int](0)

  class PreserveAspectRatio(CuteFlags, number='unsigned char', scoped=True):
    """
    The flags enum 'QSvgSymbolLike::PreserveAspectRatio' of Qt, with the 13
    names Qt gives in it. Qt names the type of its combinations
    'QSvgSymbolLike::PreserveAspectRatios'. C++ keeps these names inside the
    enum, so the class that holds the enum does not have them.
    """

    NULL = 0x0
    xMin = 0x1
    xMid = 0x2
    xMax = 0x3
    yMin = 0x4
    yMid = 0x8
    yMax = 0xc
    meet = 0x10
    slice = 0x20
    xMask = 0x3
    yMask = 0xc
    xyMask = 0xf
    meetSliceMask = 0x30

  PreserveAspectRatios = PreserveAspectRatio

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgSymbolLike'

  #  A C++ QSvgSymbolLike Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgSymbolLike'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgSymbolLike, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_rect = Field()
  m_viewBox = Field()
  m_refP = Field()
  m_pAspectRatios = Field()
  m_overflow = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rect.GET
  def _getM_rect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QSvgSymbolLike::m_rect' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSvgSymbolLike. It keeps this object alive while it is held.
    """
    #  reads the data member QRectF QSvgSymbolLike::m_rect
    address = self.uglySide.call('ritual_get_14QSvgSymbolLike6m_rect')
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_viewBox.GET
  def _getM_viewBox(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QSvgSymbolLike::m_viewBox' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSvgSymbolLike. It keeps this object alive while it is held.
    """
    #  reads the data member QRectF QSvgSymbolLike::m_viewBox
    address = self.uglySide.call('ritual_get_14QSvgSymbolLike9m_viewBox')
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_refP.GET
  def _getM_refP(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QSvgSymbolLike::m_refP' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSvgSymbolLike. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF QSvgSymbolLike::m_refP
    address = self.uglySide.call('ritual_get_14QSvgSymbolLike6m_refP')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_pAspectRatios.GET
  def _getM_pAspectRatios(self) -> PreserveAspectRatios:
    """
    Reads Qt's data member 'QSvgSymbolLike::PreserveAspectRatios
    QSvgSymbolLike::m_pAspectRatios'.
    """
    #  reads the data member PreserveAspectRatios
    #      QSvgSymbolLike::m_pAspectRatios
    return QSvgSymbolLike.PreserveAspectRatios(self.uglySide.call(
        'ritual_get_14QSvgSymbolLike15m_pAspectRatios',
    ))

  @m_overflow.GET
  def _getM_overflow(self) -> Overflow:
    """
    Reads Qt's data member 'QSvgSymbolLike::Overflow
    QSvgSymbolLike::m_overflow'.
    """
    #  reads the data member Overflow QSvgSymbolLike::m_overflow
    return QSvgSymbolLike.Overflow(self.uglySide.call(
        'ritual_get_14QSvgSymbolLike10m_overflow',
    ))

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def decoratedInternalBounds(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> QRectF:
    """
    Calls Qt's 'QRectF QSvgSymbolLike::decoratedInternalBounds(QPainter *p,
    QSvgExtraStates &states) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgsymbollike.html#decoratedInternalBounds

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSvgSymbolLike::decoratedInternalBounds(QPainter *p,
    #      QSvgExtraStates &states) const
    ritual = (
        'ritual_ZNK14QSvgSymbolLike23decoratedInternalBoundsEP8QPainterR15Q'
        'SvgExtraStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK14QSvgSymbolLike23decoratedInternalBoundsEP8QPaint'
          'erR15QSvgExtraStates')
    address = self.uglySide.call(
        ritual, self._addressOf(p), self._addressOf(states),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def requiresGroupRendering(self) -> bool:
    """
    Calls Qt's 'bool QSvgSymbolLike::requiresGroupRendering() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgsymbollike.html#requiresGroupRendering
    """
    #  bool QSvgSymbolLike::requiresGroupRendering() const
    ritual = 'ritual_ZNK14QSvgSymbolLike22requiresGroupRenderingEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QSvgSymbolLike22requiresGroupRenderingEv'
    return self.uglySide.call(ritual)

  def viewBox(self) -> QRectF:
    """
    Calls Qt's 'QRectF QSvgSymbolLike::viewBox() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgsymbollike.html#viewBox

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSvgSymbolLike::viewBox() const
    address = self.uglySide.call('ritual_ZNK14QSvgSymbolLike7viewBoxEv')
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def rect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QSvgSymbolLike::rect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgsymbollike.html#rect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSvgSymbolLike::rect() const
    address = self.uglySide.call('ritual_ZNK14QSvgSymbolLike4rectEv')
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def refP(self) -> QPointF:
    """
    Calls Qt's 'QPointF QSvgSymbolLike::refP() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgsymbollike.html#refP

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QSvgSymbolLike::refP() const
    address = self.uglySide.call('ritual_ZNK14QSvgSymbolLike4refPEv')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def aspectRatioTransform(self) -> QTransform:
    """
    Calls Qt's 'QTransform QSvgSymbolLike::aspectRatioTransform() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgsymbollike.html#aspectRatioTransform

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  QTransform QSvgSymbolLike::aspectRatioTransform() const
    address = self.uglySide.call(
        'ritual_ZNK14QSvgSymbolLike20aspectRatioTransformEv',
    )
    from ..QtGui import QTransform
    return QTransform._cuteOwning(address)

  def clipRect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QSvgSymbolLike::clipRect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgsymbollike.html#clipRect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSvgSymbolLike::clipRect() const
    address = self.uglySide.call('ritual_ZNK14QSvgSymbolLike8clipRectEv')
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def overflow(self) -> Overflow:
    """
    Calls Qt's 'Overflow QSvgSymbolLike::overflow() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgsymbollike.html#overflow

    Returns
    -------

    Overflow
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Overflow(number)' gives.
    """
    #  Overflow QSvgSymbolLike::overflow() const
    return QSvgSymbolLike.Overflow(self.uglySide.call(
        'ritual_ZNK14QSvgSymbolLike8overflowEv',
    ))

  def preserveAspectRatios(self) -> PreserveAspectRatios:
    """
    Calls Qt's 'PreserveAspectRatios QSvgSymbolLike::preserveAspectRatios()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgsymbollike.html#preserveAspectRatios

    Returns
    -------

    PreserveAspectRatios
      The value standing for the combination Qt gave back.
    """
    #  PreserveAspectRatios QSvgSymbolLike::preserveAspectRatios() const
    return QSvgSymbolLike.PreserveAspectRatios(self.uglySide.call(
        'ritual_ZNK14QSvgSymbolLike20preserveAspectRatiosEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rect.SET
  def _setM_rect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QSvgSymbolLike::m_rect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_rect', value, QRectF)
    #  writes the data member QRectF QSvgSymbolLike::m_rect
    self.uglySide.call(
        'ritual_set_14QSvgSymbolLike6m_rect', self._valueOf(value),
    )

  @m_viewBox.SET
  def _setM_viewBox(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QSvgSymbolLike::m_viewBox'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_viewBox', value, QRectF)
    #  writes the data member QRectF QSvgSymbolLike::m_viewBox
    self.uglySide.call(
        'ritual_set_14QSvgSymbolLike9m_viewBox', self._valueOf(value),
    )

  @m_refP.SET
  def _setM_refP(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QSvgSymbolLike::m_refP'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_refP', value, QPointF)
    #  writes the data member QPointF QSvgSymbolLike::m_refP
    self.uglySide.call(
        'ritual_set_14QSvgSymbolLike6m_refP',
        self._valueOf(value, 'QPointF'),
    )

  @m_pAspectRatios.SET
  def _setM_pAspectRatios(self, value: PreserveAspectRatios) -> None:
    """
    Writes Qt's data member 'QSvgSymbolLike::PreserveAspectRatios
    QSvgSymbolLike::m_pAspectRatios'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSvgSymbolLike.PreserveAspectRatios):
      raise TypeException(
          'm_pAspectRatios', value, QSvgSymbolLike.PreserveAspectRatios)
    #  writes the data member PreserveAspectRatios
    #      QSvgSymbolLike::m_pAspectRatios
    self.uglySide.call(
        'ritual_set_14QSvgSymbolLike15m_pAspectRatios', value.value,
    )

  @m_overflow.SET
  def _setM_overflow(self, value: Overflow) -> None:
    """
    Writes Qt's data member 'QSvgSymbolLike::Overflow
    QSvgSymbolLike::m_overflow'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSvgSymbolLike.Overflow):
      raise TypeException('m_overflow', value, QSvgSymbolLike.Overflow)
    #  writes the data member Overflow QSvgSymbolLike::m_overflow
    self.uglySide.call(
        'ritual_set_14QSvgSymbolLike10m_overflow', value.value,
    )

  @overload(QPainter)
  @overload(NoneType)
  def setPainterToRectAndAdjustment(self, p: Optional[QPainter]) -> None:
    """
    Calls Qt's 'void QSvgSymbolLike::setPainterToRectAndAdjustment(QPainter
    *p) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgsymbollike.html#setPainterToRectAndAdjustment

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSvgSymbolLike::setPainterToRectAndAdjustment(QPainter *p) const
    self.uglySide.call(
        'ritual_ZNK14QSvgSymbolLike29setPainterToRectAndAdjustmentEP8QPaint'
        'er',
        self._addressOf(p),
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

  @overload(
      QSvgNode, QRectF, QRectF, QPointF, PreserveAspectRatios, Overflow,
  )
  @overload(
      NoneType, QRectF, QRectF, QPointF, PreserveAspectRatios, Overflow,
  )
  def __init__(
      self,
      parent: Optional[QSvgNode],
      bounds: QRectF,
      viewBox: QRectF,
      refP: QPointF,
      pAspectRatios: PreserveAspectRatios,
      overflow: Overflow,
  ) -> None:
    """
    Notes what was given, for Qt's 'QSvgSymbolLike::QSvgSymbolLike(QSvgNode
    *parent, QRectF bounds, QRectF viewBox, QPointF refP,
    QSvgSymbolLike::PreserveAspectRatios pAspectRatios,
    QSvgSymbolLike::Overflow overflow)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsvgsymbollike.html#QSvgSymbolLike

    Parameters
    ----------

    parent : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    bounds : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    viewBox : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    refP : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    pAspectRatios : PreserveAspectRatios
      Passed on as its number.

    overflow : Overflow
      Passed on as its number.
    """
    #  QSvgSymbolLike::QSvgSymbolLike(QSvgNode *parent, QRectF bounds, QRectF
    #      viewBox, QPointF refP, QSvgSymbolLike::PreserveAspectRatios
    #      pAspectRatios, QSvgSymbolLike::Overflow overflow)
    self._noteCreation(QSvgSymbolLike, lambda: Rituals.callFrom(
        'QtSvg',
        'ritual_ZN14QSvgSymbolLikeC1EP8QSvgNode6QRectFS2_7QPointF6QFlagsINS'
        '_19PreserveAspectRatioEENS_8OverflowE',
        self._addressOf(parent), self._valueOf(bounds),
        self._valueOf(viewBox), self._valueOf(refP, 'QPointF'),
        pAspectRatios.value, overflow.value,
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
    Calls Qt's 'void QSvgSymbolLike::drawCommand(QPainter *a0,
    QSvgExtraStates &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgsymbollike.html#drawCommand

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgSymbolLike::drawCommand(QPainter *a0, QSvgExtraStates &a1)
    ritual = (
        'ritual_ZN14QSvgSymbolLike11drawCommandEP8QPainterR15QSvgExtraState'
        's')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QSvgSymbolLike11drawCommandEP8QPainterR15QSvgExtr'
          'aStates')
    self.uglySide.call(ritual, self._addressOf(p), self._addressOf(states))
