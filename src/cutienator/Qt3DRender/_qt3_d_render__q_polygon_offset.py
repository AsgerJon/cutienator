"""
Qt3DRender::QPolygonOffset binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/qpolygonoffset.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPolygonOffset(Qt3DRender.QRenderState):
  """
  The cute side of Qt's Qt3DRender::QPolygonOffset: a plain Python object
  standing in front of one C++ Qt3DRender::QPolygonOffset.

  It is built on the cute 'Qt3DRender::QRenderState', as Qt's
  Qt3DRender::QPolygonOffset is built on Qt's Qt3DRender::QRenderState, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QPolygonOffset that has a ritual and
  that Python can call so far, 9 names in all: 'metaObject', 'tr',
  'scaleFactor', 'depthSteps', 'setScaleFactor', 'setDepthSteps',
  'scaleFactorChanged', 'depthStepsChanged', 'd_func'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DRender::QPolygonOffset::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int Qt3DRender::QPolygonOffset::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'Qt3DRender::QPolygonOffset::~QPolygonOffset()': the destructor:
    Python never removes a C++ Qt3DRender::QPolygonOffset.
  - Qt's 'const QPolygonOffsetPrivate *Qt3DRender::QPolygonOffset::d_func()
    const': takes in Python what 'QPolygonOffsetPrivate
    *Qt3DRender::QPolygonOffset::d_func()' takes.

  What has no ritual
  ------------------

  2 of the 16 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ Qt3DRender::QPolygonOffset is created at the first use, not by
    'Qt3DRender::QPolygonOffset(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QPolygonOffset.
  - Qt tells when it has removed the C++ Qt3DRender::QPolygonOffset. Every
    call on the cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString Qt3DRender::QPolygonOffset::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qt3drender-qpolygonoffset.html#tr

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
    #  QString Qt3DRender::QPolygonOffset::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender14QPolygonOffset2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QPolygonOffset'
  #  The signals Qt declares in Qt3DRender::QPolygonOffset, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('scaleFactorChanged', 'depthStepsChanged')

  #  A C++ Qt3DRender::QPolygonOffset Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QPolygonOffset'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Qt3DRender::QPolygonOffset::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qpolygonoffset.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DRender::QPolygonOffset::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender14QPolygonOffset10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def scaleFactor(self) -> float:
    """
    Calls Qt's 'float Qt3DRender::QPolygonOffset::scaleFactor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qpolygonoffset.html#scaleFactor
    """
    #  float Qt3DRender::QPolygonOffset::scaleFactor() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender14QPolygonOffset11scaleFactorEv',
    )

  def depthSteps(self) -> float:
    """
    Calls Qt's 'float Qt3DRender::QPolygonOffset::depthSteps() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qpolygonoffset.html#depthSteps
    """
    #  float Qt3DRender::QPolygonOffset::depthSteps() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender14QPolygonOffset10depthStepsEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(float)
  def setScaleFactor(self, scaleFactor: float) -> None:
    """
    Calls Qt's 'void Qt3DRender::QPolygonOffset::setScaleFactor(float
    scaleFactor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qpolygonoffset.html#setScaleFactor

    Parameters
    ----------

    scaleFactor : float
      Passed on as it is.
    """
    #  void Qt3DRender::QPolygonOffset::setScaleFactor(float scaleFactor)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender14QPolygonOffset14setScaleFactorEf',
        scaleFactor,
    )

  @overload(float)
  def setDepthSteps(self, depthSteps: float) -> None:
    """
    Calls Qt's 'void Qt3DRender::QPolygonOffset::setDepthSteps(float
    depthSteps)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qpolygonoffset.html#setDepthSteps

    Parameters
    ----------

    depthSteps : float
      Passed on as it is.
    """
    #  void Qt3DRender::QPolygonOffset::setDepthSteps(float depthSteps)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender14QPolygonOffset13setDepthStepsEf', depthSteps,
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
  @overload(Qt3DCore.QNode)
  @overload(NoneType)
  def __init__(self, parent: Optional[Qt3DCore.QNode] = None) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QPolygonOffset::QPolygonOffset(Qt3DCore::QNode *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qpolygonoffset.html#QPolygonOffset

    Parameters
    ----------

    parent : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DRender::QPolygonOffset::QPolygonOffset(Qt3DCore::QNode *parent)
    self._noteCreation(QPolygonOffset, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender14QPolygonOffsetC1EPN8Qt3DCore5QNodeE',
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
  def scaleFactorChanged(self, scaleFactor: float) -> None:
    """
    Calls Qt's 'void Qt3DRender::QPolygonOffset::scaleFactorChanged(float
    scaleFactor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qpolygonoffset.html#scaleFactorChanged

    Parameters
    ----------

    scaleFactor : float
      Passed on as it is.
    """
    #  void Qt3DRender::QPolygonOffset::scaleFactorChanged(float scaleFactor)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender14QPolygonOffset18scaleFactorChangedEf',
        scaleFactor,
    )

  @overload(float)
  def depthStepsChanged(self, depthSteps: float) -> None:
    """
    Calls Qt's 'void Qt3DRender::QPolygonOffset::depthStepsChanged(float
    depthSteps)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qpolygonoffset.html#depthStepsChanged

    Parameters
    ----------

    depthSteps : float
      Passed on as it is.
    """
    #  void Qt3DRender::QPolygonOffset::depthStepsChanged(float depthSteps)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender14QPolygonOffset17depthStepsChangedEf',
        depthSteps,
    )

  def d_func(self) -> Optional[Qt3DRender.QPolygonOffsetPrivate]:
    """
    Calls Qt's 'QPolygonOffsetPrivate *Qt3DRender::QPolygonOffset::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qpolygonoffset.html#d_func

    Returns
    -------

    Optional[Qt3DRender.QPolygonOffsetPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPolygonOffsetPrivate *Qt3DRender::QPolygonOffset::d_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender14QPolygonOffset6d_funcEv',
    )
    return Qt3DRender.QPolygonOffsetPrivate._cuteAt(address)
