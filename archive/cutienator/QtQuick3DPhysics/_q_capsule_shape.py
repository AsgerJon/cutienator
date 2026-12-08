"""
QCapsuleShape binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qcapsuleshape_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QCapsuleShape to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from . import QAbstractCollisionShape

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCapsuleShape(QAbstractCollisionShape):
  """
  The cute side of Qt's QCapsuleShape: a plain Python object standing in
  front of one C++ QCapsuleShape.

  It is built on the cute 'QAbstractCollisionShape', as Qt's QCapsuleShape is
  built on Qt's QAbstractCollisionShape, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QCapsuleShape that has a ritual and that Python can
  call so far, 11 names in all: 'metaObject', 'tr', 'diameter',
  'setDiameter', 'height', 'setHeight', 'getPhysXGeometry', 'isStaticShape',
  'diameterChanged', 'heightChanged', 'updatePhysXGeometry'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QCapsuleShape that Python can read are attributes, 3 in all:
  'm_physXGeometry', 'm_diameter', 'm_height'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QCapsuleShape::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QCapsuleShape::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QCapsuleShape::~QCapsuleShape()': the destructor: Python never
    removes a C++ QCapsuleShape.
  - Qt's 'writes the data member physx::PxCapsuleGeometry *
    QCapsuleShape::m_physXGeometry': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  2 of the 17 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QCapsuleShape is created at the first use, not by
    'QCapsuleShape(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCapsuleShape.
  - Qt tells when it has removed the C++ QCapsuleShape. Every call on the
    cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString QCapsuleShape::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qcapsuleshape.html#tr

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
    #  QString QCapsuleShape::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick3DPhysics', 'ritual_ZN13QCapsuleShape2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCapsuleShape'
  #  The signals Qt declares in QCapsuleShape, by name; 'MetaCute' makes each
  #  a 'Signal'.
  __qt_signals__ = ('diameterChanged', 'heightChanged')

  #  A C++ QCapsuleShape Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCapsuleShape'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCapsuleShape, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_physXGeometry = Field()
  m_diameter = Field()
  m_height = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_physXGeometry.GET
  def _getM_physXGeometry(self) -> Optional[int]:
    """
    Reads Qt's data member 'physx::PxCapsuleGeometry *
    QCapsuleShape::m_physXGeometry'.
    """
    #  reads the data member physx::PxCapsuleGeometry *
    #      QCapsuleShape::m_physXGeometry
    return self.uglySide.call('ritual_get_13QCapsuleShape15m_physXGeometry')

  @m_diameter.GET
  def _getM_diameter(self) -> float:
    """
    Reads Qt's data member 'float QCapsuleShape::m_diameter'.
    """
    #  reads the data member float QCapsuleShape::m_diameter
    return self.uglySide.call('ritual_get_13QCapsuleShape10m_diameter')

  @m_height.GET
  def _getM_height(self) -> float:
    """
    Reads Qt's data member 'float QCapsuleShape::m_height'.
    """
    #  reads the data member float QCapsuleShape::m_height
    return self.uglySide.call('ritual_get_13QCapsuleShape8m_height')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QCapsuleShape::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcapsuleshape.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QCapsuleShape::metaObject() const
    address = self.uglySide.call('ritual_ZNK13QCapsuleShape10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def diameter(self) -> float:
    """
    Calls Qt's 'float QCapsuleShape::diameter() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcapsuleshape.html#diameter
    """
    #  float QCapsuleShape::diameter() const
    return self.uglySide.call('ritual_ZNK13QCapsuleShape8diameterEv')

  def height(self) -> float:
    """
    Calls Qt's 'float QCapsuleShape::height() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcapsuleshape.html#height
    """
    #  float QCapsuleShape::height() const
    return self.uglySide.call('ritual_ZNK13QCapsuleShape6heightEv')

  def isStaticShape(self) -> bool:
    """
    Calls Qt's 'bool QCapsuleShape::isStaticShape() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcapsuleshape.html#isStaticShape
    """
    #  bool QCapsuleShape::isStaticShape() const
    ritual = 'ritual_ZNK13QCapsuleShape13isStaticShapeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13QCapsuleShape13isStaticShapeEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_diameter.SET
  def _setM_diameter(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCapsuleShape::m_diameter'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_diameter', value, int, float)
    #  writes the data member float QCapsuleShape::m_diameter
    self.uglySide.call('ritual_set_13QCapsuleShape10m_diameter', value)

  @m_height.SET
  def _setM_height(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCapsuleShape::m_height'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_height', value, int, float)
    #  writes the data member float QCapsuleShape::m_height
    self.uglySide.call('ritual_set_13QCapsuleShape8m_height', value)

  @overload(float)
  def setDiameter(self, newDiameter: float) -> None:
    """
    Calls Qt's 'void QCapsuleShape::setDiameter(float newDiameter)'.

    Qt's own words: https://doc.qt.io/qt-6/qcapsuleshape.html#setDiameter

    Parameters
    ----------

    newDiameter : float
      Passed on as it is.
    """
    #  void QCapsuleShape::setDiameter(float newDiameter)
    self.uglySide.call(
        'ritual_ZN13QCapsuleShape11setDiameterEf', newDiameter,
    )

  @overload(float)
  def setHeight(self, newHeight: float) -> None:
    """
    Calls Qt's 'void QCapsuleShape::setHeight(float newHeight)'.

    Qt's own words: https://doc.qt.io/qt-6/qcapsuleshape.html#setHeight

    Parameters
    ----------

    newHeight : float
      Passed on as it is.
    """
    #  void QCapsuleShape::setHeight(float newHeight)
    self.uglySide.call('ritual_ZN13QCapsuleShape9setHeightEf', newHeight)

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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCapsuleShape::QCapsuleShape()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcapsuleshape.html#QCapsuleShape
    """
    #  QCapsuleShape::QCapsuleShape()
    self._noteCreation(QCapsuleShape, lambda: Rituals.callFrom(
        'QtQuick3DPhysics', 'ritual_ZN13QCapsuleShapeC1Ev',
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

  def getPhysXGeometry(self) -> Optional[int]:
    """
    Calls Qt's 'physx::PxGeometry *QCapsuleShape::getPhysXGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcapsuleshape.html#getPhysXGeometry

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'physx::PxGeometry *', as a number; None
      when Qt gave back no address.
    """
    #  physx::PxGeometry *QCapsuleShape::getPhysXGeometry()
    ritual = 'ritual_ZN13QCapsuleShape16getPhysXGeometryEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QCapsuleShape16getPhysXGeometryEv'
    return self.uglySide.call(ritual)

  def diameterChanged(self) -> None:
    """
    Calls Qt's 'void QCapsuleShape::diameterChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qcapsuleshape.html#diameterChanged
    """
    #  void QCapsuleShape::diameterChanged()
    self.uglySide.call('ritual_ZN13QCapsuleShape15diameterChangedEv')

  def heightChanged(self) -> None:
    """
    Calls Qt's 'void QCapsuleShape::heightChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qcapsuleshape.html#heightChanged
    """
    #  void QCapsuleShape::heightChanged()
    self.uglySide.call('ritual_ZN13QCapsuleShape13heightChangedEv')

  def updatePhysXGeometry(self) -> None:
    """
    Calls Qt's 'void QCapsuleShape::updatePhysXGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcapsuleshape.html#updatePhysXGeometry
    """
    #  void QCapsuleShape::updatePhysXGeometry()
    self.uglySide.call('ritual_ZN13QCapsuleShape19updatePhysXGeometryEv')
