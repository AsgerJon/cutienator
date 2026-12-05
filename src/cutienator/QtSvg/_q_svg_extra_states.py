"""
QSvgExtraStates binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QSvgExtraStates to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QSvgDocument
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSvgDocument = WAIT['QSvgDocument']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgExtraStates(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSvgExtraStates: a plain Python object standing in
  front of one C++ QSvgExtraStates.

  C++ hands a QSvgExtraStates around as a copy, so every C++ QSvgExtraStates
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSvgExtraStates that has a ritual and that Python
  can call so far, 1 name in all: 'doc'. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's QSvgExtraStates that Python
  can read are attributes, 15 in all: 'fillOpacity', 'strokeOpacity',
  'svgFont', 'textAnchor', 'fontWeight', 'fillRule', 'strokeDashOffset',
  'nestedUseLevel', 'nestedUseCount', 'trustedSource',
  'remainingNestedNodes', 'vectorEffect', 'imageRendering', 'inUse', 'm_doc';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgExtraStates::~QSvgExtraStates()': the destructor: Python
    removes its C++ QSvgExtraStates by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSvgExtraStates is created at the first use, not by
    'QSvgExtraStates(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSvgExtraStates back gives a copy the ritual made for
    Python, in a new cute QSvgExtraStates.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgExtraStates'

  #  Qt's '~QSvgExtraStates()'. Naming it makes this a value class: Python
  #  owns every C++ QSvgExtraStates behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QSvgExtraStatesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgExtraStates, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  fillOpacity = Field()
  strokeOpacity = Field()
  svgFont = Field()
  textAnchor = Field()
  fontWeight = Field()
  fillRule = Field()
  strokeDashOffset = Field()
  nestedUseLevel = Field()
  nestedUseCount = Field()
  trustedSource = Field()
  remainingNestedNodes = Field()
  vectorEffect = Field()
  imageRendering = Field()
  inUse = Field()
  m_doc = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fillOpacity.GET
  def _getFillOpacity(self) -> float:
    """
    Reads Qt's data member 'qreal QSvgExtraStates::fillOpacity'.
    """
    #  reads the data member qreal QSvgExtraStates::fillOpacity
    return self.uglySide.call('ritual_get_15QSvgExtraStates11fillOpacity')

  @strokeOpacity.GET
  def _getStrokeOpacity(self) -> float:
    """
    Reads Qt's data member 'qreal QSvgExtraStates::strokeOpacity'.
    """
    #  reads the data member qreal QSvgExtraStates::strokeOpacity
    return self.uglySide.call('ritual_get_15QSvgExtraStates13strokeOpacity')

  @svgFont.GET
  def _getSvgFont(self) -> Optional[QSvgFont]:
    """
    Reads Qt's data member 'QSvgFont * QSvgExtraStates::svgFont'.
    """
    #  reads the data member QSvgFont * QSvgExtraStates::svgFont
    address = self.uglySide.call('ritual_get_15QSvgExtraStates7svgFont')
    from . import QSvgFont
    return QSvgFont._cuteAt(address)

  @textAnchor.GET
  def _getTextAnchor(self) -> Qt.Alignment:
    """
    Reads Qt's data member 'Qt::Alignment QSvgExtraStates::textAnchor'.
    """
    #  reads the data member Qt::Alignment QSvgExtraStates::textAnchor
    return Qt.Alignment(self.uglySide.call(
        'ritual_get_15QSvgExtraStates10textAnchor',
    ))

  @fontWeight.GET
  def _getFontWeight(self) -> int:
    """
    Reads Qt's data member 'int QSvgExtraStates::fontWeight'.
    """
    #  reads the data member int QSvgExtraStates::fontWeight
    return self.uglySide.call('ritual_get_15QSvgExtraStates10fontWeight')

  @fillRule.GET
  def _getFillRule(self) -> Qt.FillRule:
    """
    Reads Qt's data member 'Qt::FillRule QSvgExtraStates::fillRule'.
    """
    #  reads the data member Qt::FillRule QSvgExtraStates::fillRule
    return Qt.FillRule(self.uglySide.call(
        'ritual_get_15QSvgExtraStates8fillRule',
    ))

  @strokeDashOffset.GET
  def _getStrokeDashOffset(self) -> float:
    """
    Reads Qt's data member 'qreal QSvgExtraStates::strokeDashOffset'.
    """
    #  reads the data member qreal QSvgExtraStates::strokeDashOffset
    return self.uglySide.call(
        'ritual_get_15QSvgExtraStates16strokeDashOffset',
    )

  @nestedUseLevel.GET
  def _getNestedUseLevel(self) -> int:
    """
    Reads Qt's data member 'int QSvgExtraStates::nestedUseLevel'.
    """
    #  reads the data member int QSvgExtraStates::nestedUseLevel
    return self.uglySide.call('ritual_get_15QSvgExtraStates14nestedUseLevel')

  @nestedUseCount.GET
  def _getNestedUseCount(self) -> int:
    """
    Reads Qt's data member 'int QSvgExtraStates::nestedUseCount'.
    """
    #  reads the data member int QSvgExtraStates::nestedUseCount
    return self.uglySide.call('ritual_get_15QSvgExtraStates14nestedUseCount')

  @trustedSource.GET
  def _getTrustedSource(self) -> bool:
    """
    Reads Qt's data member 'bool QSvgExtraStates::trustedSource'.
    """
    #  reads the data member bool QSvgExtraStates::trustedSource
    return self.uglySide.call('ritual_get_15QSvgExtraStates13trustedSource')

  @remainingNestedNodes.GET
  def _getRemainingNestedNodes(self) -> int:
    """
    Reads Qt's data member 'quint8 QSvgExtraStates::remainingNestedNodes'.
    """
    #  reads the data member quint8 QSvgExtraStates::remainingNestedNodes
    return self.uglySide.call(
        'ritual_get_15QSvgExtraStates20remainingNestedNodes',
    )

  @vectorEffect.GET
  def _getVectorEffect(self) -> bool:
    """
    Reads Qt's data member 'bool QSvgExtraStates::vectorEffect'.
    """
    #  reads the data member bool QSvgExtraStates::vectorEffect
    return self.uglySide.call('ritual_get_15QSvgExtraStates12vectorEffect')

  @imageRendering.GET
  def _getImageRendering(self) -> int:
    """
    Reads Qt's data member 'qint8 QSvgExtraStates::imageRendering'.
    """
    #  reads the data member qint8 QSvgExtraStates::imageRendering
    return self.uglySide.call('ritual_get_15QSvgExtraStates14imageRendering')

  @inUse.GET
  def _getInUse(self) -> bool:
    """
    Reads Qt's data member 'bool QSvgExtraStates::inUse'.
    """
    #  reads the data member bool QSvgExtraStates::inUse
    return self.uglySide.call('ritual_get_15QSvgExtraStates5inUse')

  @m_doc.GET
  def _getM_doc(self) -> Optional[QSvgDocument]:
    """
    Reads Qt's data member 'const QSvgDocument * QSvgExtraStates::m_doc'.
    """
    #  reads the data member const QSvgDocument * QSvgExtraStates::m_doc
    address = self.uglySide.call('ritual_get_15QSvgExtraStates5m_doc')
    from . import QSvgDocument
    return QSvgDocument._cuteAt(address)

  def doc(self) -> Optional[QSvgDocument]:
    """
    Calls Qt's 'const QSvgDocument *QSvgExtraStates::doc() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgextrastates.html#doc

    Returns
    -------

    Optional[QSvgDocument]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QSvgDocument *QSvgExtraStates::doc() const
    address = self.uglySide.call('ritual_ZNK15QSvgExtraStates3docEv')
    from . import QSvgDocument
    return QSvgDocument._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fillOpacity.SET
  def _setFillOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSvgExtraStates::fillOpacity'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('fillOpacity', value, int, float)
    #  writes the data member qreal QSvgExtraStates::fillOpacity
    self.uglySide.call('ritual_set_15QSvgExtraStates11fillOpacity', value)

  @strokeOpacity.SET
  def _setStrokeOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSvgExtraStates::strokeOpacity'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('strokeOpacity', value, int, float)
    #  writes the data member qreal QSvgExtraStates::strokeOpacity
    self.uglySide.call('ritual_set_15QSvgExtraStates13strokeOpacity', value)

  @svgFont.SET
  def _setSvgFont(self, value: QSvgFont) -> None:
    """
    Writes Qt's data member 'QSvgFont * QSvgExtraStates::svgFont'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QSvgFont
    if not isinstance(value, (QSvgFont, NoneType)):
      raise TypeException('svgFont', value, QSvgFont, NoneType)
    #  writes the data member QSvgFont * QSvgExtraStates::svgFont
    self.uglySide.call(
        'ritual_set_15QSvgExtraStates7svgFont', self._addressOf(value),
    )

  @textAnchor.SET
  def _setTextAnchor(self, value: Qt.Alignment) -> None:
    """
    Writes Qt's data member 'Qt::Alignment QSvgExtraStates::textAnchor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Alignment):
      raise TypeException('textAnchor', value, Qt.Alignment)
    #  writes the data member Qt::Alignment QSvgExtraStates::textAnchor
    self.uglySide.call(
        'ritual_set_15QSvgExtraStates10textAnchor', value.value,
    )

  @fontWeight.SET
  def _setFontWeight(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSvgExtraStates::fontWeight'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fontWeight', value, int)
    #  writes the data member int QSvgExtraStates::fontWeight
    self.uglySide.call('ritual_set_15QSvgExtraStates10fontWeight', value)

  @fillRule.SET
  def _setFillRule(self, value: Qt.FillRule) -> None:
    """
    Writes Qt's data member 'Qt::FillRule QSvgExtraStates::fillRule'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.FillRule):
      raise TypeException('fillRule', value, Qt.FillRule)
    #  writes the data member Qt::FillRule QSvgExtraStates::fillRule
    self.uglySide.call('ritual_set_15QSvgExtraStates8fillRule', value.value)

  @strokeDashOffset.SET
  def _setStrokeDashOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSvgExtraStates::strokeDashOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('strokeDashOffset', value, int, float)
    #  writes the data member qreal QSvgExtraStates::strokeDashOffset
    self.uglySide.call(
        'ritual_set_15QSvgExtraStates16strokeDashOffset', value,
    )

  @nestedUseLevel.SET
  def _setNestedUseLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSvgExtraStates::nestedUseLevel'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nestedUseLevel', value, int)
    #  writes the data member int QSvgExtraStates::nestedUseLevel
    self.uglySide.call('ritual_set_15QSvgExtraStates14nestedUseLevel', value)

  @nestedUseCount.SET
  def _setNestedUseCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSvgExtraStates::nestedUseCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nestedUseCount', value, int)
    #  writes the data member int QSvgExtraStates::nestedUseCount
    self.uglySide.call('ritual_set_15QSvgExtraStates14nestedUseCount', value)

  @trustedSource.SET
  def _setTrustedSource(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSvgExtraStates::trustedSource'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('trustedSource', value, bool)
    #  writes the data member bool QSvgExtraStates::trustedSource
    self.uglySide.call('ritual_set_15QSvgExtraStates13trustedSource', value)

  @remainingNestedNodes.SET
  def _setRemainingNestedNodes(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QSvgExtraStates::remainingNestedNodes'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('remainingNestedNodes', value, int)
    #  writes the data member quint8 QSvgExtraStates::remainingNestedNodes
    self.uglySide.call(
        'ritual_set_15QSvgExtraStates20remainingNestedNodes', value,
    )

  @vectorEffect.SET
  def _setVectorEffect(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSvgExtraStates::vectorEffect'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('vectorEffect', value, bool)
    #  writes the data member bool QSvgExtraStates::vectorEffect
    self.uglySide.call('ritual_set_15QSvgExtraStates12vectorEffect', value)

  @imageRendering.SET
  def _setImageRendering(self, value: int) -> None:
    """
    Writes Qt's data member 'qint8 QSvgExtraStates::imageRendering'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('imageRendering', value, int)
    #  writes the data member qint8 QSvgExtraStates::imageRendering
    self.uglySide.call('ritual_set_15QSvgExtraStates14imageRendering', value)

  @inUse.SET
  def _setInUse(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSvgExtraStates::inUse'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inUse', value, bool)
    #  writes the data member bool QSvgExtraStates::inUse
    self.uglySide.call('ritual_set_15QSvgExtraStates5inUse', value)

  @m_doc.SET
  def _setM_doc(self, value: QSvgDocument) -> None:
    """
    Writes Qt's data member 'const QSvgDocument * QSvgExtraStates::m_doc'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSvgDocument
    if not isinstance(value, (QSvgDocument, NoneType)):
      raise TypeException('m_doc', value, QSvgDocument, NoneType)
    #  writes the data member const QSvgDocument * QSvgExtraStates::m_doc
    self.uglySide.call(
        'ritual_set_15QSvgExtraStates5m_doc', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSvgExtraStates:
    """
    Gives a new QSvgExtraStates made by Qt's copy constructor: a C++
    QSvgExtraStates of its own, which Python owns, holding what this one
    holds.
    """
    return QSvgExtraStates(self)

  def __deepcopy__(self, memo: dict) -> QSvgExtraStates:
    """As '__copy__': C++ copies a QSvgExtraStates whole."""
    return QSvgExtraStates(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSvgExtraStates::QSvgExtraStates()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgextrastates.html#QSvgExtraStates
    """
    #  QSvgExtraStates::QSvgExtraStates()
    self._noteCreation(QSvgExtraStates, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN15QSvgExtraStatesC1Ev',
    ))

  @overload(QSvgDocument)
  @overload(NoneType)
  def __init__(self, doc: Optional[QSvgDocument]) -> None:
    """
    Notes what was given, for Qt's 'QSvgExtraStates::QSvgExtraStates(const
    QSvgDocument *doc)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgextrastates.html#QSvgExtraStates

    Parameters
    ----------

    doc : Optional[QSvgDocument]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSvgExtraStates::QSvgExtraStates(const QSvgDocument *doc)
    self._noteCreation(QSvgExtraStates, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN15QSvgExtraStatesC1EPK12QSvgDocument',
        self._addressOf(doc),
    ))

  @overload(THIS)
  def __init__(self, other: QSvgExtraStates) -> None:
    """
    Notes what was given, for Qt's 'QSvgExtraStates::QSvgExtraStates(const
    QSvgExtraStates &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgextrastates.html#QSvgExtraStates

    Parameters
    ----------

    other : QSvgExtraStates
      Passed on as a value: Qt reads the C++ QSvgExtraStates, which stays
      Python's own.
    """
    #  QSvgExtraStates::QSvgExtraStates(const QSvgExtraStates &other)
    self._noteCreation(QSvgExtraStates, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN15QSvgExtraStatesC1ERKS_', self._valueOf(other),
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
