"""
QLottieGradientHolderContent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLottie/6.12.0/QtLottie/private/qlottiegradientholder_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QLottieGradientHolderContent to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtGui import QGradient

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QLottieGradientHolderContent(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QLottieGradientHolderContent: a plain Python object
  standing in front of one C++ QLottieGradientHolderContent.

  C++ hands a QLottieGradientHolderContent around as a copy, so every C++
  QLottieGradientHolderContent behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QLottieGradientHolderContent that has a ritual and
  that Python can call so far, 8 names in all: 'value', 'gradientType',
  'startPoint', 'endPoint', 'highlightLength', 'highlightAngle',
  'setGradient', 'updateGradientProperties'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QLottieGradientHolderContent
  that Python can read are attributes, 3 in all: 'm_gradient',
  'm_startPoint', 'm_endPoint'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QLottieGradientHolderContent::~QLottieGradientHolderContent()': the
    destructor: Python removes its C++ QLottieGradientHolderContent by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QLottieGradientHolderContent is created at the first use, not by
    'QLottieGradientHolderContent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QLottieGradientHolderContent back gives a copy the
    ritual made for Python, in a new cute QLottieGradientHolderContent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLottieGradientHolderContent'

  #  Qt's '~QLottieGradientHolderContent()'. Naming it makes this a value
  #  class: Python owns every C++ QLottieGradientHolderContent behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QLottieGradientHolderContentD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLottieGradientHolderContent, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_gradient = Field()
  m_startPoint = Field()
  m_endPoint = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_gradient.GET
  def _getM_gradient(self) -> Optional[QGradient]:
    """
    Reads Qt's data member 'QGradient *
    QLottieGradientHolderContent::m_gradient'.
    """
    #  reads the data member QGradient *
    #      QLottieGradientHolderContent::m_gradient
    address = self.uglySide.call(
        'ritual_get_28QLottieGradientHolderContent10m_gradient',
    )
    return QGradient._cuteAt(address)

  @m_startPoint.GET
  def _getM_startPoint(self) -> QLottieSpatialProperty:
    """
    Reads Qt's data member 'QLottieSpatialProperty
    QLottieGradientHolderContent::m_startPoint' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QLottieGradientHolderContent. It keeps this object alive while it is
    held.
    """
    #  reads the data member QLottieSpatialProperty
    #      QLottieGradientHolderContent::m_startPoint
    address = self.uglySide.call(
        'ritual_get_28QLottieGradientHolderContent12m_startPoint',
    )
    from . import QLottieSpatialProperty
    return QLottieSpatialProperty._cuteInside(address, self)

  @m_endPoint.GET
  def _getM_endPoint(self) -> QLottieSpatialProperty:
    """
    Reads Qt's data member 'QLottieSpatialProperty
    QLottieGradientHolderContent::m_endPoint' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QLottieGradientHolderContent. It keeps this object alive while it is
    held.
    """
    #  reads the data member QLottieSpatialProperty
    #      QLottieGradientHolderContent::m_endPoint
    address = self.uglySide.call(
        'ritual_get_28QLottieGradientHolderContent10m_endPoint',
    )
    from . import QLottieSpatialProperty
    return QLottieSpatialProperty._cuteInside(address, self)

  def value(self) -> Optional[QGradient]:
    """
    Calls Qt's 'QGradient *QLottieGradientHolderContent::value() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottiegradientholdercontent.html#value

    Returns
    -------

    Optional[QGradient]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGradient *QLottieGradientHolderContent::value() const
    address = self.uglySide.call(
        'ritual_ZNK28QLottieGradientHolderContent5valueEv',
    )
    return QGradient._cuteAt(address)

  def gradientType(self) -> QGradient.Type:
    """
    Calls Qt's 'QGradient::Type QLottieGradientHolderContent::gradientType()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottiegradientholdercontent.html#gradientType

    Returns
    -------

    QGradient.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QGradient.Type(number)'
      gives.
    """
    #  QGradient::Type QLottieGradientHolderContent::gradientType() const
    return QGradient.Type(self.uglySide.call(
        'ritual_ZNK28QLottieGradientHolderContent12gradientTypeEv',
    ))

  def startPoint(self) -> QPointF:
    """
    Calls Qt's 'QPointF QLottieGradientHolderContent::startPoint() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottiegradientholdercontent.html#startPoint

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QLottieGradientHolderContent::startPoint() const
    address = self.uglySide.call(
        'ritual_ZNK28QLottieGradientHolderContent10startPointEv',
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def endPoint(self) -> QPointF:
    """
    Calls Qt's 'QPointF QLottieGradientHolderContent::endPoint() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottiegradientholdercontent.html#endPoint

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QLottieGradientHolderContent::endPoint() const
    address = self.uglySide.call(
        'ritual_ZNK28QLottieGradientHolderContent8endPointEv',
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def highlightLength(self) -> float:
    """
    Calls Qt's 'qreal QLottieGradientHolderContent::highlightLength() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottiegradientholdercontent.html#highlightLength
    """
    #  qreal QLottieGradientHolderContent::highlightLength() const
    return self.uglySide.call(
        'ritual_ZNK28QLottieGradientHolderContent15highlightLengthEv',
    )

  def highlightAngle(self) -> float:
    """
    Calls Qt's 'qreal QLottieGradientHolderContent::highlightAngle() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottiegradientholdercontent.html#highlightAngle
    """
    #  qreal QLottieGradientHolderContent::highlightAngle() const
    return self.uglySide.call(
        'ritual_ZNK28QLottieGradientHolderContent14highlightAngleEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_gradient.SET
  def _setM_gradient(self, value: QGradient) -> None:
    """
    Writes Qt's data member 'QGradient *
    QLottieGradientHolderContent::m_gradient'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QGradient, NoneType)):
      raise TypeException('m_gradient', value, QGradient, NoneType)
    #  writes the data member QGradient *
    #      QLottieGradientHolderContent::m_gradient
    self.uglySide.call(
        'ritual_set_28QLottieGradientHolderContent10m_gradient',
        self._addressOf(value),
    )

  @m_startPoint.SET
  def _setM_startPoint(self, value: QLottieSpatialProperty) -> None:
    """
    Writes Qt's data member 'QLottieSpatialProperty
    QLottieGradientHolderContent::m_startPoint'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QLottieSpatialProperty
    if not isinstance(value, QLottieSpatialProperty):
      raise TypeException('m_startPoint', value, QLottieSpatialProperty)
    #  writes the data member QLottieSpatialProperty
    #      QLottieGradientHolderContent::m_startPoint
    self.uglySide.call(
        'ritual_set_28QLottieGradientHolderContent12m_startPoint',
        self._valueOf(value),
    )

  @m_endPoint.SET
  def _setM_endPoint(self, value: QLottieSpatialProperty) -> None:
    """
    Writes Qt's data member 'QLottieSpatialProperty
    QLottieGradientHolderContent::m_endPoint'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QLottieSpatialProperty
    if not isinstance(value, QLottieSpatialProperty):
      raise TypeException('m_endPoint', value, QLottieSpatialProperty)
    #  writes the data member QLottieSpatialProperty
    #      QLottieGradientHolderContent::m_endPoint
    self.uglySide.call(
        'ritual_set_28QLottieGradientHolderContent10m_endPoint',
        self._valueOf(value),
    )

  @overload(float)
  def setGradient(self, opacity: float) -> None:
    """
    Calls Qt's 'void QLottieGradientHolderContent::setGradient(qreal
    opacity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottiegradientholdercontent.html#setGradient

    Parameters
    ----------

    opacity : float
      Passed on as it is.
    """
    #  void QLottieGradientHolderContent::setGradient(qreal opacity)
    self.uglySide.call(
        'ritual_ZN28QLottieGradientHolderContent11setGradientEd', opacity,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QLottieGradientHolderContent:
    """
    Gives a new QLottieGradientHolderContent made by Qt's copy constructor: a
    C++ QLottieGradientHolderContent of its own, which Python owns, holding
    what this one holds.
    """
    return QLottieGradientHolderContent(self)

  def __deepcopy__(self, memo: dict) -> QLottieGradientHolderContent:
    """As '__copy__': C++ copies a QLottieGradientHolderContent whole."""
    return QLottieGradientHolderContent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QLottieGradientHolderContent::QLottieGradientHolderContent()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottiegradientholdercontent.html
    """
    #  QLottieGradientHolderContent::QLottieGradientHolderContent()
    self._noteCreation(
        QLottieGradientHolderContent, lambda: Rituals.callFrom(
            'QtLottie', 'ritual_ZN28QLottieGradientHolderContentC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QLottieGradientHolderContent) -> None:
    """
    Notes what was given, for Qt's
    'QLottieGradientHolderContent::QLottieGradientHolderContent(const
    QLottieGradientHolderContent &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottiegradientholdercontent.html

    Parameters
    ----------

    other : QLottieGradientHolderContent
      Passed on as a value: Qt reads the C++ QLottieGradientHolderContent,
      which stays Python's own.
    """
    #  QLottieGradientHolderContent::QLottieGradientHolderContent(const
    #      QLottieGradientHolderContent &other)
    self._noteCreation(
        QLottieGradientHolderContent, lambda: Rituals.callFrom(
            'QtLottie', 'ritual_ZN28QLottieGradientHolderContentC1ERKS_',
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

  @overload(int)
  def updateGradientProperties(self, frame: int) -> None:
    """
    Calls Qt's 'void
    QLottieGradientHolderContent::updateGradientProperties(int frame)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottiegradientholdercontent.html

    Parameters
    ----------

    frame : int
      Passed on as it is.
    """
    #  void QLottieGradientHolderContent::updateGradientProperties(int frame)
    self.uglySide.call(
        'ritual_ZN28QLottieGradientHolderContent24updateGradientPropertiesE'
        'i',
        frame,
    )
