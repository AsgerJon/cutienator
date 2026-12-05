"""
QQuickShapeTrim binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshape_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickShapeTrim to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickShapeTrim(QObject):
  """
  The cute side of Qt's QQuickShapeTrim: a plain Python object standing in
  front of one C++ QQuickShapeTrim.

  It is built on the cute 'QObject', as Qt's QQuickShapeTrim is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickShapeTrim that has a ritual and that Python
  can call so far, 11 names in all: 'metaObject', 'tr', 'start', 'setStart',
  'end', 'setEnd', 'offset', 'setOffset', 'startChanged', 'endChanged',
  'offsetChanged'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QQuickShapeTrim that Python can read are attributes, 3
  in all: 'm_start', 'm_end', 'm_offset'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickShapeTrim::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQuickShapeTrim::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'void QQuickShapeTrim::qt_qmlMarker_anonymous()': one of Qt's own
    inner workings.

  What has no ritual
  ------------------

  2 of the 17 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickShapeTrim is created at the first use, not by
    'QQuickShapeTrim(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickShapeTrim.
  - Qt tells when it has removed the C++ QQuickShapeTrim. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuickShapeTrim, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QQuickShapeTrim::QmlIsAnonymous' of Qt, with the 1 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    yes = Kee[int](1)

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
    Calls Qt's 'QString QQuickShapeTrim::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapetrim.html#tr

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
    #  QString QQuickShapeTrim::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuickShapes', 'ritual_ZN15QQuickShapeTrim2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickShapeTrim'
  #  The signals Qt declares in QQuickShapeTrim, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('startChanged', 'endChanged', 'offsetChanged')

  #  What C++ makes a QQuickShapeTrim of, unasked, where a QQuickShapeTrim is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QQuickShapeTrim is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickShapeTrim, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_start = Field()
  m_end = Field()
  m_offset = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_start.GET
  def _getM_start(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickShapeTrim::m_start'.
    """
    #  reads the data member qreal QQuickShapeTrim::m_start
    return self.uglySide.call('ritual_get_15QQuickShapeTrim7m_start')

  @m_end.GET
  def _getM_end(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickShapeTrim::m_end'.
    """
    #  reads the data member qreal QQuickShapeTrim::m_end
    return self.uglySide.call('ritual_get_15QQuickShapeTrim5m_end')

  @m_offset.GET
  def _getM_offset(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickShapeTrim::m_offset'.
    """
    #  reads the data member qreal QQuickShapeTrim::m_offset
    return self.uglySide.call('ritual_get_15QQuickShapeTrim8m_offset')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickShapeTrim::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapetrim.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickShapeTrim::metaObject() const
    address = self.uglySide.call('ritual_ZNK15QQuickShapeTrim10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def start(self) -> float:
    """
    Calls Qt's 'qreal QQuickShapeTrim::start() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapetrim.html#start
    """
    #  qreal QQuickShapeTrim::start() const
    return self.uglySide.call('ritual_ZNK15QQuickShapeTrim5startEv')

  def end(self) -> float:
    """
    Calls Qt's 'qreal QQuickShapeTrim::end() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapetrim.html#end
    """
    #  qreal QQuickShapeTrim::end() const
    return self.uglySide.call('ritual_ZNK15QQuickShapeTrim3endEv')

  def offset(self) -> float:
    """
    Calls Qt's 'qreal QQuickShapeTrim::offset() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapetrim.html#offset
    """
    #  qreal QQuickShapeTrim::offset() const
    return self.uglySide.call('ritual_ZNK15QQuickShapeTrim6offsetEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_start.SET
  def _setM_start(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickShapeTrim::m_start'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_start', value, int, float)
    #  writes the data member qreal QQuickShapeTrim::m_start
    self.uglySide.call('ritual_set_15QQuickShapeTrim7m_start', value)

  @m_end.SET
  def _setM_end(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickShapeTrim::m_end'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_end', value, int, float)
    #  writes the data member qreal QQuickShapeTrim::m_end
    self.uglySide.call('ritual_set_15QQuickShapeTrim5m_end', value)

  @m_offset.SET
  def _setM_offset(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickShapeTrim::m_offset'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_offset', value, int, float)
    #  writes the data member qreal QQuickShapeTrim::m_offset
    self.uglySide.call('ritual_set_15QQuickShapeTrim8m_offset', value)

  @overload(float)
  def setStart(self, t: float) -> None:
    """
    Calls Qt's 'void QQuickShapeTrim::setStart(qreal t)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapetrim.html#setStart

    Parameters
    ----------

    t : float
      Passed on as it is.
    """
    #  void QQuickShapeTrim::setStart(qreal t)
    self.uglySide.call('ritual_ZN15QQuickShapeTrim8setStartEd', t)

  @overload(float)
  def setEnd(self, t: float) -> None:
    """
    Calls Qt's 'void QQuickShapeTrim::setEnd(qreal t)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapetrim.html#setEnd

    Parameters
    ----------

    t : float
      Passed on as it is.
    """
    #  void QQuickShapeTrim::setEnd(qreal t)
    self.uglySide.call('ritual_ZN15QQuickShapeTrim6setEndEd', t)

  @overload(float)
  def setOffset(self, t: float) -> None:
    """
    Calls Qt's 'void QQuickShapeTrim::setOffset(qreal t)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapetrim.html#setOffset

    Parameters
    ----------

    t : float
      Passed on as it is.
    """
    #  void QQuickShapeTrim::setOffset(qreal t)
    self.uglySide.call('ritual_ZN15QQuickShapeTrim9setOffsetEd', t)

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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QQuickShapeTrim::QQuickShapeTrim(QObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapetrim.html#QQuickShapeTrim

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickShapeTrim::QQuickShapeTrim(QObject *parent)
    self._noteCreation(QQuickShapeTrim, lambda: Rituals.callFrom(
        'QtQuickShapes', 'ritual_ZN15QQuickShapeTrimC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  def startChanged(self) -> None:
    """
    Calls Qt's 'void QQuickShapeTrim::startChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapetrim.html#startChanged
    """
    #  void QQuickShapeTrim::startChanged()
    self.uglySide.call('ritual_ZN15QQuickShapeTrim12startChangedEv')

  def endChanged(self) -> None:
    """
    Calls Qt's 'void QQuickShapeTrim::endChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapetrim.html#endChanged
    """
    #  void QQuickShapeTrim::endChanged()
    self.uglySide.call('ritual_ZN15QQuickShapeTrim10endChangedEv')

  def offsetChanged(self) -> None:
    """
    Calls Qt's 'void QQuickShapeTrim::offsetChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapetrim.html#offsetChanged
    """
    #  void QQuickShapeTrim::offsetChanged()
    self.uglySide.call('ritual_ZN15QQuickShapeTrim13offsetChangedEv')
