"""
QQuickEllipseExtruder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickellipseextruder_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickEllipseExtruder to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from . import QQuickParticleExtruder

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QPointF, QRectF
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickEllipseExtruder(QQuickParticleExtruder):
  """
  The cute side of Qt's QQuickEllipseExtruder: a plain Python object standing
  in front of one C++ QQuickEllipseExtruder.

  It is built on the cute 'QQuickParticleExtruder', as Qt's
  QQuickEllipseExtruder is built on Qt's QQuickParticleExtruder, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickEllipseExtruder that has a ritual and that
  Python can call so far, 7 names in all: 'metaObject', 'tr', 'extrude',
  'contains', 'fill', 'fillChanged', 'setFill'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QQuickEllipseExtruder
  that Python can read are attributes, 1 in all: 'm_fill'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickEllipseExtruder::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickEllipseExtruder::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 12 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickEllipseExtruder is created at the first use, not by
    'QQuickEllipseExtruder(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickEllipseExtruder.
  - Qt tells when it has removed the C++ QQuickEllipseExtruder. Every call on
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
    Calls Qt's 'QString QQuickEllipseExtruder::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickellipseextruder.html#tr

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
    #  QString QQuickEllipseExtruder::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN21QQuickEllipseExtruder2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickEllipseExtruder'
  #  The signals Qt declares in QQuickEllipseExtruder, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('fillChanged',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickEllipseExtruder, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_fill = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fill.GET
  def _getM_fill(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickEllipseExtruder::m_fill'.
    """
    #  reads the data member bool QQuickEllipseExtruder::m_fill
    return self.uglySide.call('ritual_get_21QQuickEllipseExtruder6m_fill')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickEllipseExtruder::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickellipseextruder.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickEllipseExtruder::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuickEllipseExtruder10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def fill(self) -> bool:
    """
    Calls Qt's 'bool QQuickEllipseExtruder::fill() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickellipseextruder.html#fill
    """
    #  bool QQuickEllipseExtruder::fill() const
    return self.uglySide.call('ritual_ZNK21QQuickEllipseExtruder4fillEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fill.SET
  def _setM_fill(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickEllipseExtruder::m_fill'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_fill', value, bool)
    #  writes the data member bool QQuickEllipseExtruder::m_fill
    self.uglySide.call('ritual_set_21QQuickEllipseExtruder6m_fill', value)

  @overload(bool)
  def setFill(self, arg: bool) -> None:
    """
    Calls Qt's 'void QQuickEllipseExtruder::setFill(bool arg)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickellipseextruder.html#setFill

    Parameters
    ----------

    arg : bool
      Passed on as it is.
    """
    #  void QQuickEllipseExtruder::setFill(bool arg)
    self.uglySide.call('ritual_ZN21QQuickEllipseExtruder7setFillEb', arg)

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
    'QQuickEllipseExtruder::QQuickEllipseExtruder(QObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickellipseextruder.html#QQuickEllipseExtruder

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickEllipseExtruder::QQuickEllipseExtruder(QObject *parent)
    self._noteCreation(QQuickEllipseExtruder, lambda: Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN21QQuickEllipseExtruderC1EP7QObject',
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

  @overload(QRectF)
  def extrude(self, r: QRectF) -> QPointF:
    """
    Calls Qt's 'QPointF QQuickEllipseExtruder::extrude(const QRectF &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickellipseextruder.html#extrude

    Parameters
    ----------

    r : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QQuickEllipseExtruder::extrude(const QRectF &a0)
    ritual = 'ritual_ZN21QQuickEllipseExtruder7extrudeERK6QRectF'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QQuickEllipseExtruder7extrudeERK6QRectF'
    address = self.uglySide.call(ritual, self._valueOf(r))
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  @overload(QRectF, QPointF)
  def contains(self, bounds: QRectF, point: QPointF) -> bool:
    """
    Calls Qt's 'bool QQuickEllipseExtruder::contains(const QRectF &bounds,
    const QPointF &point)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickellipseextruder.html#contains

    Parameters
    ----------

    bounds : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  bool QQuickEllipseExtruder::contains(const QRectF &bounds, const
    #      QPointF &point)
    ritual = 'ritual_ZN21QQuickEllipseExtruder8containsERK6QRectFRK7QPointF'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickEllipseExtruder8containsERK6QRectFRK7QPoint'
          'F')
    return self.uglySide.call(
        ritual, self._valueOf(bounds), self._valueOf(point, 'QPointF'),
    )

  @overload(bool)
  def fillChanged(self, arg: bool) -> None:
    """
    Calls Qt's 'void QQuickEllipseExtruder::fillChanged(bool arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickellipseextruder.html#fillChanged

    Parameters
    ----------

    arg : bool
      Passed on as it is.
    """
    #  void QQuickEllipseExtruder::fillChanged(bool arg)
    self.uglySide.call(
        'ritual_ZN21QQuickEllipseExtruder11fillChangedEb', arg,
    )
