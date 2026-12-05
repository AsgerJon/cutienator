"""
QMapQuickItemMatrix4x4 binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qdeclarativegeomapquickitem_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QMapQuickItemMatrix4x4 to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QObject
from ..QtQuick import QQuickTransform

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QMatrix4x4
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMatrix4x4 = WAIT['QMatrix4x4']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMapQuickItemMatrix4x4(QQuickTransform):
  """
  The cute side of Qt's QMapQuickItemMatrix4x4: a plain Python object
  standing in front of one C++ QMapQuickItemMatrix4x4.

  It is built on the cute 'QQuickTransform', as Qt's QMapQuickItemMatrix4x4
  is built on Qt's QQuickTransform, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QMapQuickItemMatrix4x4 that has a ritual and that
  Python can call so far, 2 names in all: 'setMatrix', 'applyTo'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QMapQuickItemMatrix4x4 that Python can read are attributes, 1 in all:
  'm_matrix'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QMapQuickItemMatrix4x4 is created at the first use, not by
    'QMapQuickItemMatrix4x4(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMapQuickItemMatrix4x4.
  - Qt tells when it has removed the C++ QMapQuickItemMatrix4x4. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMapQuickItemMatrix4x4'

  #  What C++ makes a QMapQuickItemMatrix4x4 of, unasked, where a
  #  QMapQuickItemMatrix4x4 is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QMapQuickItemMatrix4x4 is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ QMapQuickItemMatrix4x4 Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QMapQuickItemMatrix4x4'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMapQuickItemMatrix4x4, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_matrix = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_matrix.GET
  def _getM_matrix(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4 QMapQuickItemMatrix4x4::m_matrix' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QMapQuickItemMatrix4x4. It keeps this object
    alive while it is held.
    """
    #  reads the data member QMatrix4x4 QMapQuickItemMatrix4x4::m_matrix
    address = self.uglySide.call(
        'ritual_get_22QMapQuickItemMatrix4x48m_matrix',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_matrix.SET
  def _setM_matrix(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4 QMapQuickItemMatrix4x4::m_matrix'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('m_matrix', value, QMatrix4x4)
    #  writes the data member QMatrix4x4 QMapQuickItemMatrix4x4::m_matrix
    self.uglySide.call(
        'ritual_set_22QMapQuickItemMatrix4x48m_matrix', self._valueOf(value),
    )

  @overload(QMatrix4x4)
  def setMatrix(self, matrix: QMatrix4x4) -> None:
    """
    Calls Qt's 'void QMapQuickItemMatrix4x4::setMatrix(const QMatrix4x4
    &matrix)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmapquickitemmatrix4x4.html#setMatrix

    Parameters
    ----------

    matrix : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.
    """
    #  void QMapQuickItemMatrix4x4::setMatrix(const QMatrix4x4 &matrix)
    self.uglySide.call(
        'ritual_ZN22QMapQuickItemMatrix4x49setMatrixERK10QMatrix4x4',
        self._valueOf(matrix),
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
    'QMapQuickItemMatrix4x4::QMapQuickItemMatrix4x4(QObject *parent)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmapquickitemmatrix4x4.html#QMapQuickItemMatrix4x4

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QMapQuickItemMatrix4x4::QMapQuickItemMatrix4x4(QObject *parent)
    self._noteCreation(QMapQuickItemMatrix4x4, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN22QMapQuickItemMatrix4x4C1EP7QObject',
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

  @overload(QMatrix4x4)
  @overload(NoneType)
  def applyTo(self, matrix: Optional[QMatrix4x4]) -> None:
    """
    Calls Qt's 'void QMapQuickItemMatrix4x4::applyTo(QMatrix4x4 *matrix)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmapquickitemmatrix4x4.html#applyTo

    Parameters
    ----------

    matrix : Optional[QMatrix4x4]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMapQuickItemMatrix4x4::applyTo(QMatrix4x4 *matrix) const
    ritual = 'ritual_ZNK22QMapQuickItemMatrix4x47applyToEP10QMatrix4x4'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK22QMapQuickItemMatrix4x47applyToEP10QMatrix4x4'
    self.uglySide.call(ritual, self._addressOf(matrix))
