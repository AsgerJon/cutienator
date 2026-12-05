"""
QQuickTurbulenceAffector binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickturbulence_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQuickTurbulenceAffector to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtQuick import QQuickItem
from . import QQuickParticleAffector

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QRectF, QUrl
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRectF = WAIT['QRectF']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickTurbulenceAffector(QQuickParticleAffector):
  """
  The cute side of Qt's QQuickTurbulenceAffector: a plain Python object
  standing in front of one C++ QQuickTurbulenceAffector.

  It is built on the cute 'QQuickParticleAffector', as Qt's
  QQuickTurbulenceAffector is built on Qt's QQuickParticleAffector, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickTurbulenceAffector that has a ritual and that
  Python can call so far, 13 names in all: 'metaObject', 'tr',
  'affectSystem', 'strength', 'noiseSource', 'strengthChanged',
  'noiseSourceChanged', 'setStrength', 'setNoiseSource', 'geometryChange',
  'ensureInit', 'initializeGrid', 'boundsRespectingField'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickTurbulenceAffector that Python can read are attributes, 6 in all:
  'm_strength', 'm_gridSize', 'm_field', 'm_vectorField', 'm_inited',
  'm_noiseSource'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickTurbulenceAffector::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQuickTurbulenceAffector::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuickTurbulenceAffector::~QQuickTurbulenceAffector()': the
    destructor: Python never removes a C++ QQuickTurbulenceAffector.
  - Qt's 'writes the data member qreal ** QQuickTurbulenceAffector::m_field':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointF **
    QQuickTurbulenceAffector::m_vectorField': a data member of a type Python
    has no way to hand over yet.

  What has no ritual
  ------------------

  3 of the 20 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQuickTurbulenceAffector is created at the first use, not by
    'QQuickTurbulenceAffector(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickTurbulenceAffector.
  - Qt tells when it has removed the C++ QQuickTurbulenceAffector. Every call
    on the cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString QQuickTurbulenceAffector::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickturbulenceaffector.html#tr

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
    #  QString QQuickTurbulenceAffector::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN24QQuickTurbulenceAffector2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickTurbulenceAffector'
  #  The signals Qt declares in QQuickTurbulenceAffector, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('strengthChanged', 'noiseSourceChanged')

  #  A C++ QQuickTurbulenceAffector Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickTurbulenceAffector'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickTurbulenceAffector, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_strength = Field()
  m_gridSize = Field()
  m_field = Field()
  m_vectorField = Field()
  m_inited = Field()
  m_noiseSource = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_strength.GET
  def _getM_strength(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickTurbulenceAffector::m_strength'.
    """
    #  reads the data member qreal QQuickTurbulenceAffector::m_strength
    return self.uglySide.call(
        'ritual_get_24QQuickTurbulenceAffector10m_strength',
    )

  @m_gridSize.GET
  def _getM_gridSize(self) -> int:
    """
    Reads Qt's data member 'int QQuickTurbulenceAffector::m_gridSize'.
    """
    #  reads the data member int QQuickTurbulenceAffector::m_gridSize
    return self.uglySide.call(
        'ritual_get_24QQuickTurbulenceAffector10m_gridSize',
    )

  @m_field.GET
  def _getM_field(self) -> Optional[int]:
    """
    Reads Qt's data member 'qreal ** QQuickTurbulenceAffector::m_field'.
    """
    #  reads the data member qreal ** QQuickTurbulenceAffector::m_field
    return self.uglySide.call(
        'ritual_get_24QQuickTurbulenceAffector7m_field',
    )

  @m_vectorField.GET
  def _getM_vectorField(self) -> Optional[int]:
    """
    Reads Qt's data member 'QPointF **
    QQuickTurbulenceAffector::m_vectorField'.
    """
    #  reads the data member QPointF **
    #      QQuickTurbulenceAffector::m_vectorField
    return self.uglySide.call(
        'ritual_get_24QQuickTurbulenceAffector13m_vectorField',
    )

  @m_inited.GET
  def _getM_inited(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTurbulenceAffector::m_inited'.
    """
    #  reads the data member bool QQuickTurbulenceAffector::m_inited
    return self.uglySide.call(
        'ritual_get_24QQuickTurbulenceAffector8m_inited',
    )

  @m_noiseSource.GET
  def _getM_noiseSource(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQuickTurbulenceAffector::m_noiseSource' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickTurbulenceAffector. It keeps this object
    alive while it is held.
    """
    #  reads the data member QUrl QQuickTurbulenceAffector::m_noiseSource
    address = self.uglySide.call(
        'ritual_get_24QQuickTurbulenceAffector13m_noiseSource',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickTurbulenceAffector::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickturbulenceaffector.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickTurbulenceAffector::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickTurbulenceAffector10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def strength(self) -> float:
    """
    Calls Qt's 'qreal QQuickTurbulenceAffector::strength() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickturbulenceaffector.html#strength
    """
    #  qreal QQuickTurbulenceAffector::strength() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickTurbulenceAffector8strengthEv',
    )

  def noiseSource(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQuickTurbulenceAffector::noiseSource() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickturbulenceaffector.html#noiseSource

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQuickTurbulenceAffector::noiseSource() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickTurbulenceAffector11noiseSourceEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_strength.SET
  def _setM_strength(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickTurbulenceAffector::m_strength'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_strength', value, int, float)
    #  writes the data member qreal QQuickTurbulenceAffector::m_strength
    self.uglySide.call(
        'ritual_set_24QQuickTurbulenceAffector10m_strength', value,
    )

  @m_gridSize.SET
  def _setM_gridSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickTurbulenceAffector::m_gridSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_gridSize', value, int)
    #  writes the data member int QQuickTurbulenceAffector::m_gridSize
    self.uglySide.call(
        'ritual_set_24QQuickTurbulenceAffector10m_gridSize', value,
    )

  @m_inited.SET
  def _setM_inited(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTurbulenceAffector::m_inited'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_inited', value, bool)
    #  writes the data member bool QQuickTurbulenceAffector::m_inited
    self.uglySide.call(
        'ritual_set_24QQuickTurbulenceAffector8m_inited', value,
    )

  @m_noiseSource.SET
  def _setM_noiseSource(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQuickTurbulenceAffector::m_noiseSource'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_noiseSource', value, QUrl)
    #  writes the data member QUrl QQuickTurbulenceAffector::m_noiseSource
    self.uglySide.call(
        'ritual_set_24QQuickTurbulenceAffector13m_noiseSource',
        self._valueOf(value),
    )

  @overload(float)
  def setStrength(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickTurbulenceAffector::setStrength(qreal arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickturbulenceaffector.html#setStrength

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickTurbulenceAffector::setStrength(qreal arg)
    self.uglySide.call(
        'ritual_ZN24QQuickTurbulenceAffector11setStrengthEd', arg,
    )

  @overload(QUrl)
  def setNoiseSource(self, arg: QUrl) -> None:
    """
    Calls Qt's 'void QQuickTurbulenceAffector::setNoiseSource(const QUrl
    &arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickturbulenceaffector.html#setNoiseSource

    Parameters
    ----------

    arg : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQuickTurbulenceAffector::setNoiseSource(const QUrl &arg)
    self.uglySide.call(
        'ritual_ZN24QQuickTurbulenceAffector14setNoiseSourceERK4QUrl',
        self._valueOf(arg),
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
    'QQuickTurbulenceAffector::QQuickTurbulenceAffector(QQuickItem *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickturbulenceaffector.html

    Parameters
    ----------

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickTurbulenceAffector::QQuickTurbulenceAffector(QQuickItem *parent)
    self._noteCreation(QQuickTurbulenceAffector, lambda: Rituals.callFrom(
        'QtQuickParticles',
        'ritual_ZN24QQuickTurbulenceAffectorC1EP10QQuickItem',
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

  @overload(float)
  def affectSystem(self, dt: float) -> None:
    """
    Calls Qt's 'void QQuickTurbulenceAffector::affectSystem(qreal dt)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickturbulenceaffector.html#affectSystem

    Parameters
    ----------

    dt : float
      Passed on as it is.
    """
    #  void QQuickTurbulenceAffector::affectSystem(qreal dt)
    ritual = 'ritual_ZN24QQuickTurbulenceAffector12affectSystemEd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QQuickTurbulenceAffector12affectSystemEd'
    self.uglySide.call(ritual, dt)

  @overload(float)
  def strengthChanged(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickTurbulenceAffector::strengthChanged(qreal arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickturbulenceaffector.html#strengthChanged

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickTurbulenceAffector::strengthChanged(qreal arg)
    self.uglySide.call(
        'ritual_ZN24QQuickTurbulenceAffector15strengthChangedEd', arg,
    )

  @overload(QUrl)
  def noiseSourceChanged(self, arg: QUrl) -> None:
    """
    Calls Qt's 'void QQuickTurbulenceAffector::noiseSourceChanged(const QUrl
    &arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickturbulenceaffector.html#noiseSourceChanged

    Parameters
    ----------

    arg : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQuickTurbulenceAffector::noiseSourceChanged(const QUrl &arg)
    self.uglySide.call(
        'ritual_ZN24QQuickTurbulenceAffector18noiseSourceChangedERK4QUrl',
        self._valueOf(arg),
    )

  @overload(QRectF, QRectF)
  def geometryChange(self, newGeometry: QRectF, oldGeometry: QRectF) -> None:
    """
    Calls Qt's 'void QQuickTurbulenceAffector::geometryChange(const QRectF
    &newGeometry, const QRectF &oldGeometry)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickturbulenceaffector.html#geometryChange

    Parameters
    ----------

    newGeometry : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    oldGeometry : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuickTurbulenceAffector::geometryChange(const QRectF
    #      &newGeometry, const QRectF &oldGeometry)
    ritual = (
        'ritual_ZN24QQuickTurbulenceAffector14geometryChangeERK6QRectFS2_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QQuickTurbulenceAffector14geometryChangeERK6QRect'
          'FS2_')
    self.uglySide.call(
        ritual, self._valueOf(newGeometry), self._valueOf(oldGeometry),
    )

  def ensureInit(self) -> None:
    """
    Calls Qt's 'void QQuickTurbulenceAffector::ensureInit()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickturbulenceaffector.html#ensureInit
    """
    #  void QQuickTurbulenceAffector::ensureInit()
    self.uglySide.call('ritual_ZN24QQuickTurbulenceAffector10ensureInitEv')

  def initializeGrid(self) -> None:
    """
    Calls Qt's 'void QQuickTurbulenceAffector::initializeGrid()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickturbulenceaffector.html#initializeGrid
    """
    #  void QQuickTurbulenceAffector::initializeGrid()
    self.uglySide.call(
        'ritual_ZN24QQuickTurbulenceAffector14initializeGridEv',
    )

  @overload(int, int)
  def boundsRespectingField(self, x: int, y: int) -> float:
    """
    Calls Qt's 'qreal QQuickTurbulenceAffector::boundsRespectingField(int x,
    int y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickturbulenceaffector.html

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  qreal QQuickTurbulenceAffector::boundsRespectingField(int x, int y)
    return self.uglySide.call(
        'ritual_ZN24QQuickTurbulenceAffector21boundsRespectingFieldEii',
        x, y,
    )
