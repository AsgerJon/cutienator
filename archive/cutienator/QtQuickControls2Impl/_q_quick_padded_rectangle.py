"""
QQuickPaddedRectangle binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickControls2Impl/6.12.0/QtQuickControls2Impl/private/qquickpaddedrectangle_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickPaddedRectangle to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtQuick import QQuickItem, QQuickRectangle

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtQuick import QSGNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSGNode = WAIT['QSGNode']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickPaddedRectangle(QQuickRectangle):
  """
  The cute side of Qt's QQuickPaddedRectangle: a plain Python object standing
  in front of one C++ QQuickPaddedRectangle.

  It is built on the cute 'QQuickRectangle', as Qt's QQuickPaddedRectangle is
  built on Qt's QQuickRectangle, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickPaddedRectangle that has a ritual and that
  Python can call so far, 23 names in all: 'metaObject', 'tr', 'padding',
  'setPadding', 'resetPadding', 'topPadding', 'setTopPadding',
  'resetTopPadding', 'leftPadding', 'setLeftPadding', 'resetLeftPadding',
  'rightPadding', 'setRightPadding', 'resetRightPadding', 'bottomPadding',
  'setBottomPadding', 'resetBottomPadding', 'paddingChanged',
  'topPaddingChanged', 'leftPaddingChanged', 'rightPaddingChanged',
  'bottomPaddingChanged', 'updatePaintNode'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QQuickPaddedRectangle that
  Python can read are attributes, 9 in all: 'm_padding', 'm_topPadding',
  'm_leftPadding', 'm_rightPadding', 'm_bottomPadding', 'm_hasTopPadding',
  'm_hasLeftPadding', 'm_hasRightPadding', 'm_hasBottomPadding'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickPaddedRectangle::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickPaddedRectangle::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 32 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickPaddedRectangle is created at the first use, not by
    'QQuickPaddedRectangle(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickPaddedRectangle.
  - Qt tells when it has removed the C++ QQuickPaddedRectangle. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QQuickPaddedRectangle::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpaddedrectangle.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickPaddedRectangle::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuickControls2Impl',
        'ritual_ZN21QQuickPaddedRectangle2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPaddedRectangle'
  #  The signals Qt declares in QQuickPaddedRectangle, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'paddingChanged', 'topPaddingChanged', 'leftPaddingChanged',
      'rightPaddingChanged', 'bottomPaddingChanged',
  )

  #  What C++ makes a QQuickPaddedRectangle of, unasked, where a
  #  QQuickPaddedRectangle is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQuickPaddedRectangle is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQuickItem',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickPaddedRectangle, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_padding = Field()
  m_topPadding = Field()
  m_leftPadding = Field()
  m_rightPadding = Field()
  m_bottomPadding = Field()
  m_hasTopPadding = Field()
  m_hasLeftPadding = Field()
  m_hasRightPadding = Field()
  m_hasBottomPadding = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_padding.GET
  def _getM_padding(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPaddedRectangle::m_padding'.
    """
    #  reads the data member qreal QQuickPaddedRectangle::m_padding
    return self.uglySide.call('ritual_get_21QQuickPaddedRectangle9m_padding')

  @m_topPadding.GET
  def _getM_topPadding(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPaddedRectangle::m_topPadding'.
    """
    #  reads the data member qreal QQuickPaddedRectangle::m_topPadding
    return self.uglySide.call(
        'ritual_get_21QQuickPaddedRectangle12m_topPadding',
    )

  @m_leftPadding.GET
  def _getM_leftPadding(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPaddedRectangle::m_leftPadding'.
    """
    #  reads the data member qreal QQuickPaddedRectangle::m_leftPadding
    return self.uglySide.call(
        'ritual_get_21QQuickPaddedRectangle13m_leftPadding',
    )

  @m_rightPadding.GET
  def _getM_rightPadding(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPaddedRectangle::m_rightPadding'.
    """
    #  reads the data member qreal QQuickPaddedRectangle::m_rightPadding
    return self.uglySide.call(
        'ritual_get_21QQuickPaddedRectangle14m_rightPadding',
    )

  @m_bottomPadding.GET
  def _getM_bottomPadding(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPaddedRectangle::m_bottomPadding'.
    """
    #  reads the data member qreal QQuickPaddedRectangle::m_bottomPadding
    return self.uglySide.call(
        'ritual_get_21QQuickPaddedRectangle15m_bottomPadding',
    )

  @m_hasTopPadding.GET
  def _getM_hasTopPadding(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPaddedRectangle::m_hasTopPadding'.
    """
    #  reads the data member bool QQuickPaddedRectangle::m_hasTopPadding
    return self.uglySide.call(
        'ritual_get_21QQuickPaddedRectangle15m_hasTopPadding',
    )

  @m_hasLeftPadding.GET
  def _getM_hasLeftPadding(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPaddedRectangle::m_hasLeftPadding'.
    """
    #  reads the data member bool QQuickPaddedRectangle::m_hasLeftPadding
    return self.uglySide.call(
        'ritual_get_21QQuickPaddedRectangle16m_hasLeftPadding',
    )

  @m_hasRightPadding.GET
  def _getM_hasRightPadding(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPaddedRectangle::m_hasRightPadding'.
    """
    #  reads the data member bool QQuickPaddedRectangle::m_hasRightPadding
    return self.uglySide.call(
        'ritual_get_21QQuickPaddedRectangle17m_hasRightPadding',
    )

  @m_hasBottomPadding.GET
  def _getM_hasBottomPadding(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPaddedRectangle::m_hasBottomPadding'.
    """
    #  reads the data member bool QQuickPaddedRectangle::m_hasBottomPadding
    return self.uglySide.call(
        'ritual_get_21QQuickPaddedRectangle18m_hasBottomPadding',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickPaddedRectangle::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpaddedrectangle.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickPaddedRectangle::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuickPaddedRectangle10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def padding(self) -> float:
    """
    Calls Qt's 'qreal QQuickPaddedRectangle::padding() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpaddedrectangle.html#padding
    """
    #  qreal QQuickPaddedRectangle::padding() const
    return self.uglySide.call('ritual_ZNK21QQuickPaddedRectangle7paddingEv')

  def topPadding(self) -> float:
    """
    Calls Qt's 'qreal QQuickPaddedRectangle::topPadding() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpaddedrectangle.html#topPadding
    """
    #  qreal QQuickPaddedRectangle::topPadding() const
    return self.uglySide.call(
        'ritual_ZNK21QQuickPaddedRectangle10topPaddingEv',
    )

  def leftPadding(self) -> float:
    """
    Calls Qt's 'qreal QQuickPaddedRectangle::leftPadding() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpaddedrectangle.html#leftPadding
    """
    #  qreal QQuickPaddedRectangle::leftPadding() const
    return self.uglySide.call(
        'ritual_ZNK21QQuickPaddedRectangle11leftPaddingEv',
    )

  def rightPadding(self) -> float:
    """
    Calls Qt's 'qreal QQuickPaddedRectangle::rightPadding() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpaddedrectangle.html#rightPadding
    """
    #  qreal QQuickPaddedRectangle::rightPadding() const
    return self.uglySide.call(
        'ritual_ZNK21QQuickPaddedRectangle12rightPaddingEv',
    )

  def bottomPadding(self) -> float:
    """
    Calls Qt's 'qreal QQuickPaddedRectangle::bottomPadding() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpaddedrectangle.html#bottomPadding
    """
    #  qreal QQuickPaddedRectangle::bottomPadding() const
    return self.uglySide.call(
        'ritual_ZNK21QQuickPaddedRectangle13bottomPaddingEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_padding.SET
  def _setM_padding(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPaddedRectangle::m_padding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_padding', value, int, float)
    #  writes the data member qreal QQuickPaddedRectangle::m_padding
    self.uglySide.call('ritual_set_21QQuickPaddedRectangle9m_padding', value)

  @m_topPadding.SET
  def _setM_topPadding(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPaddedRectangle::m_topPadding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_topPadding', value, int, float)
    #  writes the data member qreal QQuickPaddedRectangle::m_topPadding
    self.uglySide.call(
        'ritual_set_21QQuickPaddedRectangle12m_topPadding', value,
    )

  @m_leftPadding.SET
  def _setM_leftPadding(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPaddedRectangle::m_leftPadding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_leftPadding', value, int, float)
    #  writes the data member qreal QQuickPaddedRectangle::m_leftPadding
    self.uglySide.call(
        'ritual_set_21QQuickPaddedRectangle13m_leftPadding', value,
    )

  @m_rightPadding.SET
  def _setM_rightPadding(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPaddedRectangle::m_rightPadding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_rightPadding', value, int, float)
    #  writes the data member qreal QQuickPaddedRectangle::m_rightPadding
    self.uglySide.call(
        'ritual_set_21QQuickPaddedRectangle14m_rightPadding', value,
    )

  @m_bottomPadding.SET
  def _setM_bottomPadding(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPaddedRectangle::m_bottomPadding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_bottomPadding', value, int, float)
    #  writes the data member qreal QQuickPaddedRectangle::m_bottomPadding
    self.uglySide.call(
        'ritual_set_21QQuickPaddedRectangle15m_bottomPadding', value,
    )

  @m_hasTopPadding.SET
  def _setM_hasTopPadding(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPaddedRectangle::m_hasTopPadding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasTopPadding', value, bool)
    #  writes the data member bool QQuickPaddedRectangle::m_hasTopPadding
    self.uglySide.call(
        'ritual_set_21QQuickPaddedRectangle15m_hasTopPadding', value,
    )

  @m_hasLeftPadding.SET
  def _setM_hasLeftPadding(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPaddedRectangle::m_hasLeftPadding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasLeftPadding', value, bool)
    #  writes the data member bool QQuickPaddedRectangle::m_hasLeftPadding
    self.uglySide.call(
        'ritual_set_21QQuickPaddedRectangle16m_hasLeftPadding', value,
    )

  @m_hasRightPadding.SET
  def _setM_hasRightPadding(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPaddedRectangle::m_hasRightPadding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasRightPadding', value, bool)
    #  writes the data member bool QQuickPaddedRectangle::m_hasRightPadding
    self.uglySide.call(
        'ritual_set_21QQuickPaddedRectangle17m_hasRightPadding', value,
    )

  @m_hasBottomPadding.SET
  def _setM_hasBottomPadding(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPaddedRectangle::m_hasBottomPadding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasBottomPadding', value, bool)
    #  writes the data member bool QQuickPaddedRectangle::m_hasBottomPadding
    self.uglySide.call(
        'ritual_set_21QQuickPaddedRectangle18m_hasBottomPadding', value,
    )

  @overload(float)
  def setPadding(self, padding: float) -> None:
    """
    Calls Qt's 'void QQuickPaddedRectangle::setPadding(qreal padding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpaddedrectangle.html#setPadding

    Parameters
    ----------

    padding : float
      Passed on as it is.
    """
    #  void QQuickPaddedRectangle::setPadding(qreal padding)
    self.uglySide.call(
        'ritual_ZN21QQuickPaddedRectangle10setPaddingEd', padding,
    )

  @overload(float)
  def setTopPadding(self, padding: float) -> None:
    """
    Calls Qt's 'void QQuickPaddedRectangle::setTopPadding(qreal padding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpaddedrectangle.html#setTopPadding

    Parameters
    ----------

    padding : float
      Passed on as it is.
    """
    #  void QQuickPaddedRectangle::setTopPadding(qreal padding)
    self.uglySide.call(
        'ritual_ZN21QQuickPaddedRectangle13setTopPaddingEd', padding,
    )

  @overload(float, bool)
  def setTopPadding(self, padding: float, has: bool) -> None:
    """
    Calls Qt's 'void QQuickPaddedRectangle::setTopPadding(qreal padding, bool
    has)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpaddedrectangle.html#setTopPadding

    Parameters
    ----------

    padding : float
      Passed on as it is.

    has : bool
      Passed on as it is.
    """
    #  void QQuickPaddedRectangle::setTopPadding(qreal padding, bool has)
    self.uglySide.call(
        'ritual_ZN21QQuickPaddedRectangle13setTopPaddingEdb', padding, has,
    )

  @overload(float)
  def setLeftPadding(self, padding: float) -> None:
    """
    Calls Qt's 'void QQuickPaddedRectangle::setLeftPadding(qreal padding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpaddedrectangle.html#setLeftPadding

    Parameters
    ----------

    padding : float
      Passed on as it is.
    """
    #  void QQuickPaddedRectangle::setLeftPadding(qreal padding)
    self.uglySide.call(
        'ritual_ZN21QQuickPaddedRectangle14setLeftPaddingEd', padding,
    )

  @overload(float, bool)
  def setLeftPadding(self, padding: float, has: bool) -> None:
    """
    Calls Qt's 'void QQuickPaddedRectangle::setLeftPadding(qreal padding,
    bool has)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpaddedrectangle.html#setLeftPadding

    Parameters
    ----------

    padding : float
      Passed on as it is.

    has : bool
      Passed on as it is.
    """
    #  void QQuickPaddedRectangle::setLeftPadding(qreal padding, bool has)
    self.uglySide.call(
        'ritual_ZN21QQuickPaddedRectangle14setLeftPaddingEdb', padding, has,
    )

  @overload(float)
  def setRightPadding(self, padding: float) -> None:
    """
    Calls Qt's 'void QQuickPaddedRectangle::setRightPadding(qreal padding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpaddedrectangle.html#setRightPadding

    Parameters
    ----------

    padding : float
      Passed on as it is.
    """
    #  void QQuickPaddedRectangle::setRightPadding(qreal padding)
    self.uglySide.call(
        'ritual_ZN21QQuickPaddedRectangle15setRightPaddingEd', padding,
    )

  @overload(float, bool)
  def setRightPadding(self, padding: float, has: bool) -> None:
    """
    Calls Qt's 'void QQuickPaddedRectangle::setRightPadding(qreal padding,
    bool has)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpaddedrectangle.html#setRightPadding

    Parameters
    ----------

    padding : float
      Passed on as it is.

    has : bool
      Passed on as it is.
    """
    #  void QQuickPaddedRectangle::setRightPadding(qreal padding, bool has)
    self.uglySide.call(
        'ritual_ZN21QQuickPaddedRectangle15setRightPaddingEdb', padding, has,
    )

  @overload(float)
  def setBottomPadding(self, padding: float) -> None:
    """
    Calls Qt's 'void QQuickPaddedRectangle::setBottomPadding(qreal padding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpaddedrectangle.html#setBottomPadding

    Parameters
    ----------

    padding : float
      Passed on as it is.
    """
    #  void QQuickPaddedRectangle::setBottomPadding(qreal padding)
    self.uglySide.call(
        'ritual_ZN21QQuickPaddedRectangle16setBottomPaddingEd', padding,
    )

  @overload(float, bool)
  def setBottomPadding(self, padding: float, has: bool) -> None:
    """
    Calls Qt's 'void QQuickPaddedRectangle::setBottomPadding(qreal padding,
    bool has)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpaddedrectangle.html#setBottomPadding

    Parameters
    ----------

    padding : float
      Passed on as it is.

    has : bool
      Passed on as it is.
    """
    #  void QQuickPaddedRectangle::setBottomPadding(qreal padding, bool has)
    self.uglySide.call(
        'ritual_ZN21QQuickPaddedRectangle16setBottomPaddingEdb',
        padding, has,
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
  @overload(QQuickItem)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuickItem] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuickPaddedRectangle::QQuickPaddedRectangle(QQuickItem *parent)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpaddedrectangle.html#QQuickPaddedRectangle

    Parameters
    ----------

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickPaddedRectangle::QQuickPaddedRectangle(QQuickItem *parent)
    self._noteCreation(QQuickPaddedRectangle, lambda: Rituals.callFrom(
        'QtQuickControls2Impl',
        'ritual_ZN21QQuickPaddedRectangleC1EP10QQuickItem',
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

  def resetPadding(self) -> None:
    """
    Calls Qt's 'void QQuickPaddedRectangle::resetPadding()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpaddedrectangle.html#resetPadding
    """
    #  void QQuickPaddedRectangle::resetPadding()
    self.uglySide.call('ritual_ZN21QQuickPaddedRectangle12resetPaddingEv')

  def resetTopPadding(self) -> None:
    """
    Calls Qt's 'void QQuickPaddedRectangle::resetTopPadding()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpaddedrectangle.html#resetTopPadding
    """
    #  void QQuickPaddedRectangle::resetTopPadding()
    self.uglySide.call('ritual_ZN21QQuickPaddedRectangle15resetTopPaddingEv')

  def resetLeftPadding(self) -> None:
    """
    Calls Qt's 'void QQuickPaddedRectangle::resetLeftPadding()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpaddedrectangle.html#resetLeftPadding
    """
    #  void QQuickPaddedRectangle::resetLeftPadding()
    self.uglySide.call(
        'ritual_ZN21QQuickPaddedRectangle16resetLeftPaddingEv',
    )

  def resetRightPadding(self) -> None:
    """
    Calls Qt's 'void QQuickPaddedRectangle::resetRightPadding()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpaddedrectangle.html#resetRightPadding
    """
    #  void QQuickPaddedRectangle::resetRightPadding()
    self.uglySide.call(
        'ritual_ZN21QQuickPaddedRectangle17resetRightPaddingEv',
    )

  def resetBottomPadding(self) -> None:
    """
    Calls Qt's 'void QQuickPaddedRectangle::resetBottomPadding()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpaddedrectangle.html#resetBottomPadding
    """
    #  void QQuickPaddedRectangle::resetBottomPadding()
    self.uglySide.call(
        'ritual_ZN21QQuickPaddedRectangle18resetBottomPaddingEv',
    )

  def paddingChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPaddedRectangle::paddingChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpaddedrectangle.html#paddingChanged
    """
    #  void QQuickPaddedRectangle::paddingChanged()
    self.uglySide.call('ritual_ZN21QQuickPaddedRectangle14paddingChangedEv')

  def topPaddingChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPaddedRectangle::topPaddingChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpaddedrectangle.html#topPaddingChanged
    """
    #  void QQuickPaddedRectangle::topPaddingChanged()
    self.uglySide.call(
        'ritual_ZN21QQuickPaddedRectangle17topPaddingChangedEv',
    )

  def leftPaddingChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPaddedRectangle::leftPaddingChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpaddedrectangle.html#leftPaddingChanged
    """
    #  void QQuickPaddedRectangle::leftPaddingChanged()
    self.uglySide.call(
        'ritual_ZN21QQuickPaddedRectangle18leftPaddingChangedEv',
    )

  def rightPaddingChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPaddedRectangle::rightPaddingChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpaddedrectangle.html#rightPaddingChanged
    """
    #  void QQuickPaddedRectangle::rightPaddingChanged()
    self.uglySide.call(
        'ritual_ZN21QQuickPaddedRectangle19rightPaddingChangedEv',
    )

  def bottomPaddingChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPaddedRectangle::bottomPaddingChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpaddedrectangle.html#bottomPaddingChanged
    """
    #  void QQuickPaddedRectangle::bottomPaddingChanged()
    self.uglySide.call(
        'ritual_ZN21QQuickPaddedRectangle20bottomPaddingChangedEv',
    )

  @overload(QSGNode, QQuickItem.UpdatePaintNodeData)
  @overload(QSGNode, NoneType)
  @overload(NoneType, QQuickItem.UpdatePaintNodeData)
  @overload(NoneType, NoneType)
  def updatePaintNode(
      self,
      node: Optional[QSGNode],
      data: Optional[QQuickItem.UpdatePaintNodeData],
  ) -> Optional[QSGNode]:
    """
    Calls Qt's 'QSGNode *QQuickPaddedRectangle::updatePaintNode(QSGNode *a0,
    UpdatePaintNodeData *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpaddedrectangle.html#updatePaintNode

    Parameters
    ----------

    node : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    data : Optional[QQuickItem.UpdatePaintNodeData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGNode *QQuickPaddedRectangle::updatePaintNode(QSGNode *a0,
    #      UpdatePaintNodeData *a1)
    ritual = (
        'ritual_ZN21QQuickPaddedRectangle15updatePaintNodeEP7QSGNodePN10QQu'
        'ickItem19UpdatePaintNodeDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickPaddedRectangle15updatePaintNodeEP7QSGNodeP'
          'N10QQuickItem19UpdatePaintNodeDataE')
    address = self.uglySide.call(
        ritual, self._addressOf(node, 'QSGNode'), self._addressOf(data),
    )
    from ..QtQuick import QSGNode
    return QSGNode._cuteAt(address)
