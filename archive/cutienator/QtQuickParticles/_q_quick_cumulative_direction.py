"""
QQuickCumulativeDirection binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickcumulativedirection_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickCumulativeDirection to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from . import QQuickDirection

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QPointF
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickCumulativeDirection(QQuickDirection):
  """
  The cute side of Qt's QQuickCumulativeDirection: a plain Python object
  standing in front of one C++ QQuickCumulativeDirection.

  It is built on the cute 'QQuickDirection', as Qt's
  QQuickCumulativeDirection is built on Qt's QQuickDirection, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickCumulativeDirection that has a ritual and that
  Python can call so far, 3 names in all: 'metaObject', 'tr', 'sample'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickCumulativeDirection that Python can read are attributes, 1 in all:
  'm_directions'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickCumulativeDirection::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQuickCumulativeDirection::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQmlListProperty<QQuickDirection>
    QQuickCumulativeDirection::directions()': gives a type Python has no way
    to take yet.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickCumulativeDirection is created at the first use, not by
    'QQuickCumulativeDirection(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickCumulativeDirection.
  - Qt tells when it has removed the C++ QQuickCumulativeDirection. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickCumulativeDirection that has no cute function
    yet, 'directions', holds a function that raises 'NotImplementedError',
    and its docstring says why.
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
    Calls Qt's 'QString QQuickCumulativeDirection::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcumulativedirection.html#tr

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
    #  QString QQuickCumulativeDirection::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtQuickParticles',
        'ritual_ZN25QQuickCumulativeDirection2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickCumulativeDirection'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickCumulativeDirection, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_directions = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_directions.GET
  def _getM_directions(self) -> QList[QQuickDirection]:
    """
    Reads Qt's data member 'QList<QQuickDirection *>
    QQuickCumulativeDirection::m_directions' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickCumulativeDirection. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickDirection *>
    #      QQuickCumulativeDirection::m_directions
    address = self.uglySide.call(
        'ritual_get_25QQuickCumulativeDirection12m_directions',
    )
    return QList[QQuickDirection]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickCumulativeDirection::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcumulativedirection.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickCumulativeDirection::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK25QQuickCumulativeDirection10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_directions.SET
  def _setM_directions(self, value: QList[QQuickDirection]) -> None:
    """
    Writes Qt's data member 'QList<QQuickDirection *>
    QQuickCumulativeDirection::m_directions'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickDirection](value)
    if not isinstance(value, QList[QQuickDirection]):
      raise TypeException('m_directions', value, QList[QQuickDirection])
    #  writes the data member QList<QQuickDirection *>
    #      QQuickCumulativeDirection::m_directions
    self.uglySide.call(
        'ritual_set_25QQuickCumulativeDirection12m_directions',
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

  @overload()
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuickCumulativeDirection::QQuickCumulativeDirection(QObject *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcumulativedirection.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickCumulativeDirection::QQuickCumulativeDirection(QObject *parent)
    self._noteCreation(QQuickCumulativeDirection, lambda: Rituals.callFrom(
        'QtQuickParticles',
        'ritual_ZN25QQuickCumulativeDirectionC1EP7QObject',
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

  @overload(QPointF)
  def sample(self, from_: QPointF) -> QPointF:
    """
    Calls Qt's 'QPointF QQuickCumulativeDirection::sample(const QPointF
    &from)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcumulativedirection.html#sample

    Parameters
    ----------

    from_ : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QQuickCumulativeDirection::sample(const QPointF &from)
    ritual = 'ritual_ZN25QQuickCumulativeDirection6sampleERK7QPointF'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN25QQuickCumulativeDirection6sampleERK7QPointF'
    address = self.uglySide.call(ritual, self._valueOf(from_, 'QPointF'))
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  @staticmethod
  def directions(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuickDirection>
    QQuickCumulativeDirection::directions()': gives a type Python has no way
    to take yet.
    """
    raise NotImplementedError(
        "'QQuickCumulativeDirection.directions' has no cute function yet. "
        "Qt's 'QQmlListProperty<QQuickDirection> "
        "QQuickCumulativeDirection::directions()': gives a type Python has "
        "no way to take yet.")
