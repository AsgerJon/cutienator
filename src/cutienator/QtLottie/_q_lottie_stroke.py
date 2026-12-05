"""
QLottieStroke binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLottie/6.12.0/QtLottie/private/qlottiestroke_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QLottieStroke to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QLottieBase, QLottieShape
from ..QtCore import Qt, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QLottieRenderer
  from ..QtCore import QJsonObject
  from ..QtGui import QColor, QPen
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QJsonObject = WAIT['QJsonObject']
  QLottieRenderer = WAIT['QLottieRenderer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QLottieStroke(QLottieShape):
  """
  The cute side of Qt's QLottieStroke: a plain Python object standing in
  front of one C++ QLottieStroke.

  It is built on the cute 'QLottieShape', as Qt's QLottieStroke is built on
  Qt's QLottieShape, and has everything that class has.

  C++ hands a QLottieStroke around as a copy, so every C++ QLottieStroke
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QLottieStroke that has a ritual and that Python can
  call so far, 8 names in all: 'clone', 'updateProperties', 'render',
  'parse', 'pen', 'opacity', 'getColor', 'updateDashPattern'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QLottieStroke that Python can read are attributes, 6 in all: 'm_capStyle',
  'm_joinStyle', 'm_miterLimit', 'm_currentDashPattern', 'm_isDashed',
  'm_isDashPatternAnimated'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QLottieProperty4D<QVector4D> QLottieStroke::colorProperty() const':
    gives a type Python has no way to take yet.
  - Qt's 'QLottieProperty<qreal> QLottieStroke::opacityProperty() const':
    gives a type Python has no way to take yet.
  - Qt's 'QLottieProperty<qreal> QLottieStroke::widthProperty() const': gives
    a type Python has no way to take yet.
  - Qt's 'QLottieProperty<qreal> QLottieStroke::dashOffsetProperty() const':
    gives a type Python has no way to take yet.
  - Qt's 'QLottieStroke::~QLottieStroke()': the destructor: Python removes
    its C++ QLottieStroke by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QLottieStroke is created at the first use, not by
    'QLottieStroke(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QLottieStroke back gives a copy the ritual made for
    Python, in a new cute QLottieStroke.
  - Each name of Qt's QLottieStroke that has no cute function yet,
    'colorProperty', 'dashOffsetProperty', 'opacityProperty',
    'widthProperty', holds a function that raises 'NotImplementedError', and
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
  __qt_class__ = 'QLottieStroke'

  #  What C++ makes a QLottieStroke of, unasked, where a QLottieStroke is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QLottieStroke is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QLottieBase',)

  #  A C++ QLottieStroke Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QLottieStroke'

  #  The functions Qt calls itself that QLottieStroke is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'pen': (
          ('_ZNK13QLottieStroke3penEv',
           ('address', 'value', 'QtGui:QPen'),
           ()),
      ),
  }

  #  Qt's '~QLottieStroke()'. Naming it makes this a value class: Python owns
  #  every C++ QLottieStroke behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QLottieStrokeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLottieStroke, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_capStyle = Field()
  m_joinStyle = Field()
  m_miterLimit = Field()
  m_currentDashPattern = Field()
  m_isDashed = Field()
  m_isDashPatternAnimated = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_capStyle.GET
  def _getM_capStyle(self) -> Qt.PenCapStyle:
    """
    Reads Qt's data member 'Qt::PenCapStyle QLottieStroke::m_capStyle'.
    """
    #  reads the data member Qt::PenCapStyle QLottieStroke::m_capStyle
    return Qt.PenCapStyle(self.uglySide.call(
        'ritual_get_13QLottieStroke10m_capStyle',
    ))

  @m_joinStyle.GET
  def _getM_joinStyle(self) -> Qt.PenJoinStyle:
    """
    Reads Qt's data member 'Qt::PenJoinStyle QLottieStroke::m_joinStyle'.
    """
    #  reads the data member Qt::PenJoinStyle QLottieStroke::m_joinStyle
    return Qt.PenJoinStyle(self.uglySide.call(
        'ritual_get_13QLottieStroke11m_joinStyle',
    ))

  @m_miterLimit.GET
  def _getM_miterLimit(self) -> float:
    """
    Reads Qt's data member 'qreal QLottieStroke::m_miterLimit'.
    """
    #  reads the data member qreal QLottieStroke::m_miterLimit
    return self.uglySide.call('ritual_get_13QLottieStroke12m_miterLimit')

  @m_currentDashPattern.GET
  def _getM_currentDashPattern(self) -> QList[float]:
    """
    Reads Qt's data member 'QList<qreal> QLottieStroke::m_currentDashPattern'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QLottieStroke. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<qreal> QLottieStroke::m_currentDashPattern
    address = self.uglySide.call(
        'ritual_get_13QLottieStroke20m_currentDashPattern',
    )
    return QList[float]._cuteInside(address, self)

  @m_isDashed.GET
  def _getM_isDashed(self) -> bool:
    """
    Reads Qt's data member 'bool QLottieStroke::m_isDashed'.
    """
    #  reads the data member bool QLottieStroke::m_isDashed
    return self.uglySide.call('ritual_get_13QLottieStroke10m_isDashed')

  @m_isDashPatternAnimated.GET
  def _getM_isDashPatternAnimated(self) -> bool:
    """
    Reads Qt's data member 'bool QLottieStroke::m_isDashPatternAnimated'.
    """
    #  reads the data member bool QLottieStroke::m_isDashPatternAnimated
    return self.uglySide.call(
        'ritual_get_13QLottieStroke23m_isDashPatternAnimated',
    )

  def clone(self) -> Optional[QLottieBase]:
    """
    Calls Qt's 'QLottieBase *QLottieStroke::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottiestroke.html#clone

    Returns
    -------

    Optional[QLottieBase]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLottieBase *QLottieStroke::clone() const
    ritual = 'ritual_ZNK13QLottieStroke5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13QLottieStroke5cloneEv'
    address = self.uglySide.call(ritual)
    return QLottieBase._cuteAt(address)

  def pen(self) -> QPen:
    """
    Calls Qt's 'QPen QLottieStroke::pen() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottiestroke.html#pen

    Returns
    -------

    QPen
      A new cute QPen around the copy Qt gave back. Python owns it.
    """
    #  QPen QLottieStroke::pen() const
    ritual = 'ritual_ZNK13QLottieStroke3penEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13QLottieStroke3penEv'
    address = self.uglySide.call(ritual)
    from ..QtGui import QPen
    return QPen._cuteOwning(address)

  def opacity(self) -> float:
    """
    Calls Qt's 'qreal QLottieStroke::opacity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottiestroke.html#opacity
    """
    #  qreal QLottieStroke::opacity() const
    return self.uglySide.call('ritual_ZNK13QLottieStroke7opacityEv')

  def getColor(self) -> QColor:
    """
    Calls Qt's 'QColor QLottieStroke::getColor() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottiestroke.html#getColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QLottieStroke::getColor() const
    address = self.uglySide.call('ritual_ZNK13QLottieStroke8getColorEv')
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_capStyle.SET
  def _setM_capStyle(self, value: Qt.PenCapStyle) -> None:
    """
    Writes Qt's data member 'Qt::PenCapStyle QLottieStroke::m_capStyle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.PenCapStyle):
      raise TypeException('m_capStyle', value, Qt.PenCapStyle)
    #  writes the data member Qt::PenCapStyle QLottieStroke::m_capStyle
    self.uglySide.call('ritual_set_13QLottieStroke10m_capStyle', value.value)

  @m_joinStyle.SET
  def _setM_joinStyle(self, value: Qt.PenJoinStyle) -> None:
    """
    Writes Qt's data member 'Qt::PenJoinStyle QLottieStroke::m_joinStyle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.PenJoinStyle):
      raise TypeException('m_joinStyle', value, Qt.PenJoinStyle)
    #  writes the data member Qt::PenJoinStyle QLottieStroke::m_joinStyle
    self.uglySide.call(
        'ritual_set_13QLottieStroke11m_joinStyle', value.value,
    )

  @m_miterLimit.SET
  def _setM_miterLimit(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QLottieStroke::m_miterLimit'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_miterLimit', value, int, float)
    #  writes the data member qreal QLottieStroke::m_miterLimit
    self.uglySide.call('ritual_set_13QLottieStroke12m_miterLimit', value)

  @m_currentDashPattern.SET
  def _setM_currentDashPattern(self, value: QList[float]) -> None:
    """
    Writes Qt's data member 'QList<qreal>
    QLottieStroke::m_currentDashPattern'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[float](value)
    if not isinstance(value, QList[float]):
      raise TypeException('m_currentDashPattern', value, QList[float])
    #  writes the data member QList<qreal>
    #      QLottieStroke::m_currentDashPattern
    self.uglySide.call(
        'ritual_set_13QLottieStroke20m_currentDashPattern',
        self._valueOf(value),
    )

  @m_isDashed.SET
  def _setM_isDashed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QLottieStroke::m_isDashed'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isDashed', value, bool)
    #  writes the data member bool QLottieStroke::m_isDashed
    self.uglySide.call('ritual_set_13QLottieStroke10m_isDashed', value)

  @m_isDashPatternAnimated.SET
  def _setM_isDashPatternAnimated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QLottieStroke::m_isDashPatternAnimated'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isDashPatternAnimated', value, bool)
    #  writes the data member bool QLottieStroke::m_isDashPatternAnimated
    self.uglySide.call(
        'ritual_set_13QLottieStroke23m_isDashPatternAnimated', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QLottieStroke:
    """
    Gives a new QLottieStroke made by Qt's copy constructor: a C++
    QLottieStroke of its own, which Python owns, holding what this one holds.
    """
    return QLottieStroke(self)

  def __deepcopy__(self, memo: dict) -> QLottieStroke:
    """As '__copy__': C++ copies a QLottieStroke whole."""
    return QLottieStroke(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QLottieStroke) -> None:
    """
    Notes what was given, for Qt's 'QLottieStroke::QLottieStroke(const
    QLottieStroke &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qlottiestroke.html#QLottieStroke

    Parameters
    ----------

    other : QLottieStroke
      Passed on as a value: Qt reads the C++ QLottieStroke, which stays
      Python's own.
    """
    #  QLottieStroke::QLottieStroke(const QLottieStroke &other)
    self._noteCreation(QLottieStroke, lambda: Rituals.callFrom(
        'QtLottie', 'ritual_ZN13QLottieStrokeC1ERKS_', self._valueOf(other),
    ))

  @overload()
  @overload(QLottieBase)
  @overload(NoneType)
  def __init__(self, parent: Optional[QLottieBase] = None) -> None:
    """
    Notes what was given, for Qt's 'QLottieStroke::QLottieStroke(QLottieBase
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qlottiestroke.html#QLottieStroke

    Parameters
    ----------

    parent : Optional[QLottieBase]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QLottieStroke::QLottieStroke(QLottieBase *parent)
    self._noteCreation(QLottieStroke, lambda: Rituals.callFrom(
        'QtLottie', 'ritual_ZN13QLottieStrokeC1EP11QLottieBase',
        self._addressOf(parent),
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
  def updateProperties(self, frame: int) -> None:
    """
    Calls Qt's 'void QLottieStroke::updateProperties(int frame)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottiestroke.html#updateProperties

    Parameters
    ----------

    frame : int
      Passed on as it is.
    """
    #  void QLottieStroke::updateProperties(int frame)
    ritual = 'ritual_ZN13QLottieStroke16updatePropertiesEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QLottieStroke16updatePropertiesEi'
    self.uglySide.call(ritual, frame)

  @overload(QLottieRenderer)
  def render(self, renderer: QLottieRenderer) -> None:
    """
    Calls Qt's 'void QLottieStroke::render(QLottieRenderer &renderer) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottiestroke.html#render

    Parameters
    ----------

    renderer : QLottieRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QLottieStroke::render(QLottieRenderer &renderer) const
    ritual = 'ritual_ZNK13QLottieStroke6renderER15QLottieRenderer'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13QLottieStroke6renderER15QLottieRenderer'
    self.uglySide.call(ritual, self._addressOf(renderer))

  @overload(QJsonObject)
  def parse(self, definition: QJsonObject) -> int:
    """
    Calls Qt's 'int QLottieStroke::parse(const QJsonObject &definition)'.

    Qt's own words: https://doc.qt.io/qt-6/qlottiestroke.html#parse

    Parameters
    ----------

    definition : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  int QLottieStroke::parse(const QJsonObject &definition)
    ritual = 'ritual_ZN13QLottieStroke5parseERK11QJsonObject'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QLottieStroke5parseERK11QJsonObject'
    return self.uglySide.call(ritual, self._valueOf(definition))

  def updateDashPattern(self) -> None:
    """
    Calls Qt's 'void QLottieStroke::updateDashPattern()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottiestroke.html#updateDashPattern
    """
    #  void QLottieStroke::updateDashPattern()
    self.uglySide.call('ritual_ZN13QLottieStroke17updateDashPatternEv')

  @staticmethod
  def colorProperty(*__, **_) -> Never:
    """
    Qt's 'QLottieProperty4D<QVector4D> QLottieStroke::colorProperty() const':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QLottieStroke.colorProperty' has no cute function yet. Qt's "
        "'QLottieProperty4D<QVector4D> QLottieStroke::colorProperty() "
        "const': gives a type Python has no way to take yet.")

  @staticmethod
  def dashOffsetProperty(*__, **_) -> Never:
    """
    Qt's 'QLottieProperty<qreal> QLottieStroke::dashOffsetProperty() const':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QLottieStroke.dashOffsetProperty' has no cute function yet. Qt's "
        "'QLottieProperty<qreal> QLottieStroke::dashOffsetProperty() "
        "const': gives a type Python has no way to take yet.")

  @staticmethod
  def opacityProperty(*__, **_) -> Never:
    """
    Qt's 'QLottieProperty<qreal> QLottieStroke::opacityProperty() const':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QLottieStroke.opacityProperty' has no cute function yet. Qt's "
        "'QLottieProperty<qreal> QLottieStroke::opacityProperty() const': "
        "gives a type Python has no way to take yet.")

  @staticmethod
  def widthProperty(*__, **_) -> Never:
    """
    Qt's 'QLottieProperty<qreal> QLottieStroke::widthProperty() const': gives
    a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QLottieStroke.widthProperty' has no cute function yet. Qt's "
        "'QLottieProperty<qreal> QLottieStroke::widthProperty() const': "
        "gives a type Python has no way to take yet.")
