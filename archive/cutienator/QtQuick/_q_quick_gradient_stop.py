"""
QQuickGradientStop binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickrectangle_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickGradientStop to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QColor
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickGradientStop(QObject):
  """
  The cute side of Qt's QQuickGradientStop: a plain Python object standing in
  front of one C++ QQuickGradientStop.

  It is built on the cute 'QObject', as Qt's QQuickGradientStop is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickGradientStop that has a ritual and that Python
  can call so far, 7 names in all: 'metaObject', 'tr', 'position',
  'setPosition', 'color', 'setColor', 'updateGradient'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickGradientStop that Python can read are attributes, 2 in all:
  'm_position', 'm_color'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickGradientStop::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQuickGradientStop::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 12 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickGradientStop is created at the first use, not by
    'QQuickGradientStop(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickGradientStop.
  - Qt tells when it has removed the C++ QQuickGradientStop. Every call on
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
    Calls Qt's 'QString QQuickGradientStop::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgradientstop.html#tr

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
    #  QString QQuickGradientStop::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN18QQuickGradientStop2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickGradientStop'

  #  What C++ makes a QQuickGradientStop of, unasked, where a
  #  QQuickGradientStop is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQuickGradientStop is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickGradientStop, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_position = Field()
  m_color = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_position.GET
  def _getM_position(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickGradientStop::m_position'.
    """
    #  reads the data member qreal QQuickGradientStop::m_position
    return self.uglySide.call('ritual_get_18QQuickGradientStop10m_position')

  @m_color.GET
  def _getM_color(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickGradientStop::m_color' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickGradientStop. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor QQuickGradientStop::m_color
    address = self.uglySide.call('ritual_get_18QQuickGradientStop7m_color')
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickGradientStop::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgradientstop.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickGradientStop::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18QQuickGradientStop10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def position(self) -> float:
    """
    Calls Qt's 'qreal QQuickGradientStop::position() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgradientstop.html#position
    """
    #  qreal QQuickGradientStop::position() const
    return self.uglySide.call('ritual_ZNK18QQuickGradientStop8positionEv')

  def color(self) -> QColor:
    """
    Calls Qt's 'QColor QQuickGradientStop::color() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgradientstop.html#color

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QQuickGradientStop::color() const
    address = self.uglySide.call('ritual_ZNK18QQuickGradientStop5colorEv')
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_position.SET
  def _setM_position(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickGradientStop::m_position'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_position', value, int, float)
    #  writes the data member qreal QQuickGradientStop::m_position
    self.uglySide.call('ritual_set_18QQuickGradientStop10m_position', value)

  @m_color.SET
  def _setM_color(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QQuickGradientStop::m_color'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_color', value, QColor)
    #  writes the data member QColor QQuickGradientStop::m_color
    self.uglySide.call(
        'ritual_set_18QQuickGradientStop7m_color', self._valueOf(value),
    )

  @overload(float)
  def setPosition(self, position: float) -> None:
    """
    Calls Qt's 'void QQuickGradientStop::setPosition(qreal position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgradientstop.html#setPosition

    Parameters
    ----------

    position : float
      Passed on as it is.
    """
    #  void QQuickGradientStop::setPosition(qreal position)
    self.uglySide.call(
        'ritual_ZN18QQuickGradientStop11setPositionEd', position,
    )

  @overload(QColor)
  def setColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QQuickGradientStop::setColor(const QColor &color)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgradientstop.html#setColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuickGradientStop::setColor(const QColor &color)
    self.uglySide.call(
        'ritual_ZN18QQuickGradientStop8setColorERK6QColor',
        self._valueOf(color),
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuickGradientStop::QQuickGradientStop(QObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgradientstop.html#QQuickGradientStop

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickGradientStop::QQuickGradientStop(QObject *parent)
    self._noteCreation(QQuickGradientStop, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN18QQuickGradientStopC1EP7QObject',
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

  def updateGradient(self) -> None:
    """
    Calls Qt's 'void QQuickGradientStop::updateGradient()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgradientstop.html#updateGradient
    """
    #  void QQuickGradientStop::updateGradient()
    self.uglySide.call('ritual_ZN18QQuickGradientStop14updateGradientEv')


#  Qt's 'QList<QQuickGradientStop *>': the list of QQuickGradientStop, which
#  'QList[QQuickGradientStop]' gives. It is made here, so that there is one
#  as soon as there can be a QQuickGradientStop.
QList.createSpecialization(
    QQuickGradientStop, 'address',
    make='ritual_list_make_QQuickGradientStop_ptr',
    add='ritual_list_add_QQuickGradientStop_ptr',
    size='ritual_list_size_QQuickGradientStop_ptr',
    at='ritual_list_at_QQuickGradientStop_ptr',
    drop='ritual_list_drop_QQuickGradientStop_ptr',
)
