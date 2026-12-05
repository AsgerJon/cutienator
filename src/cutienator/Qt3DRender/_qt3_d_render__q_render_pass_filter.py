"""
Qt3DRender::QRenderPassFilter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/qrenderpassfilter.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRenderPassFilter(Qt3DRender.QFrameGraphNode):
  """
  The cute side of Qt's Qt3DRender::QRenderPassFilter: a plain Python object
  standing in front of one C++ Qt3DRender::QRenderPassFilter.

  It is built on the cute 'Qt3DRender::QFrameGraphNode', as Qt's
  Qt3DRender::QRenderPassFilter is built on Qt's Qt3DRender::QFrameGraphNode,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QRenderPassFilter that has a ritual and
  that Python can call so far, 9 names in all: 'metaObject', 'tr',
  'matchAny', 'addMatch', 'removeMatch', 'addParameter', 'removeParameter',
  'parameters', 'd_func'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DRender::QRenderPassFilter::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int Qt3DRender::QRenderPassFilter::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'Qt3DRender::QRenderPassFilter::~QRenderPassFilter()': the
    destructor: Python never removes a C++ Qt3DRender::QRenderPassFilter.
  - Qt's 'const QRenderPassFilterPrivate
    *Qt3DRender::QRenderPassFilter::d_func() const': takes in Python what
    'QRenderPassFilterPrivate *Qt3DRender::QRenderPassFilter::d_func()'
    takes.

  What has no ritual
  ------------------

  2 of the 17 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ Qt3DRender::QRenderPassFilter is created at the first use, not by
    'Qt3DRender::QRenderPassFilter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QRenderPassFilter.
  - Qt tells when it has removed the C++ Qt3DRender::QRenderPassFilter. Every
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
    Calls Qt's 'QString Qt3DRender::QRenderPassFilter::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderpassfilter.html#tr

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
    #  QString Qt3DRender::QRenderPassFilter::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender17QRenderPassFilter2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QRenderPassFilter'

  #  A C++ Qt3DRender::QRenderPassFilter Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QRenderPassFilter'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *Qt3DRender::QRenderPassFilter::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderpassfilter.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DRender::QRenderPassFilter::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender17QRenderPassFilter10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def matchAny(self) -> QList[Qt3DRender.QFilterKey]:
    """
    Calls Qt's 'QList<QFilterKey *> Qt3DRender::QRenderPassFilter::matchAny()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderpassfilter.html#matchAny

    Returns
    -------

    QList[Qt3DRender.QFilterKey]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QFilterKey *> Qt3DRender::QRenderPassFilter::matchAny() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender17QRenderPassFilter8matchAnyEv',
    )
    return QList[Qt3DRender.QFilterKey]._cuteOwning(address)

  def parameters(self) -> QList[Qt3DRender.QParameter]:
    """
    Calls Qt's 'QList<QParameter *>
    Qt3DRender::QRenderPassFilter::parameters() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderpassfilter.html#parameters

    Returns
    -------

    QList[Qt3DRender.QParameter]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QParameter *> Qt3DRender::QRenderPassFilter::parameters() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender17QRenderPassFilter10parametersEv',
    )
    return QList[Qt3DRender.QParameter]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    'Qt3DRender::QRenderPassFilter::QRenderPassFilter(Qt3DCore::QNode
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderpassfilter.html

    Parameters
    ----------

    parent : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DRender::QRenderPassFilter::QRenderPassFilter(Qt3DCore::QNode
    #      *parent)
    self._noteCreation(QRenderPassFilter, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender17QRenderPassFilterC1EPN8Qt3DCore5QNodeE',
        self._addressOf(parent),
    ))

  @overload(WAIT['Qt3DRender.QRenderPassFilterPrivate'])
  @overload(WAIT['Qt3DRender.QRenderPassFilterPrivate'], Qt3DCore.QNode)
  @overload(WAIT['Qt3DRender.QRenderPassFilterPrivate'], NoneType)
  def __init__(
      self,
      dd: Qt3DRender.QRenderPassFilterPrivate,
      parent: Optional[Qt3DCore.QNode] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QRenderPassFilter::QRenderPassFilter(
    QRenderPassFilterPrivate &dd, Qt3DCore::QNode *parent)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderpassfilter.html

    Parameters
    ----------

    dd : Qt3DRender.QRenderPassFilterPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DRender::QRenderPassFilter::QRenderPassFilter(
    #      QRenderPassFilterPrivate &dd, Qt3DCore::QNode *parent)
    self._noteCreation(QRenderPassFilter, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender17QRenderPassFilterC1ERNS_24QRenderPassFilter'
        'PrivateEPN8Qt3DCore5QNodeE',
        self._addressOf(dd), self._addressOf(parent),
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

  @overload(WAIT['Qt3DRender.QFilterKey'])
  @overload(NoneType)
  def addMatch(self, filterKey: Optional[Qt3DRender.QFilterKey]) -> None:
    """
    Calls Qt's 'void Qt3DRender::QRenderPassFilter::addMatch(QFilterKey
    *filterKey)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderpassfilter.html#addMatch

    Parameters
    ----------

    filterKey : Optional[Qt3DRender.QFilterKey]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::QRenderPassFilter::addMatch(QFilterKey *filterKey)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender17QRenderPassFilter8addMatchEPNS_10QFilterKey'
        'E',
        self._addressOf(filterKey),
    )

  @overload(WAIT['Qt3DRender.QFilterKey'])
  @overload(NoneType)
  def removeMatch(self, filterKey: Optional[Qt3DRender.QFilterKey]) -> None:
    """
    Calls Qt's 'void Qt3DRender::QRenderPassFilter::removeMatch(QFilterKey
    *filterKey)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderpassfilter.html#removeMatch

    Parameters
    ----------

    filterKey : Optional[Qt3DRender.QFilterKey]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::QRenderPassFilter::removeMatch(QFilterKey *filterKey)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender17QRenderPassFilter11removeMatchEPNS_10QFilte'
        'rKeyE',
        self._addressOf(filterKey),
    )

  @overload(WAIT['Qt3DRender.QParameter'])
  @overload(NoneType)
  def addParameter(self, parameter: Optional[Qt3DRender.QParameter]) -> None:
    """
    Calls Qt's 'void Qt3DRender::QRenderPassFilter::addParameter(QParameter
    *parameter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderpassfilter.html#addParameter

    Parameters
    ----------

    parameter : Optional[Qt3DRender.QParameter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::QRenderPassFilter::addParameter(QParameter
    #      *parameter)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender17QRenderPassFilter12addParameterEPNS_10QPara'
        'meterE',
        self._addressOf(parameter),
    )

  @overload(WAIT['Qt3DRender.QParameter'])
  @overload(NoneType)
  def removeParameter(
      self,
      parameter: Optional[Qt3DRender.QParameter],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::QRenderPassFilter::removeParameter(QParameter *parameter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderpassfilter.html#removeParameter

    Parameters
    ----------

    parameter : Optional[Qt3DRender.QParameter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::QRenderPassFilter::removeParameter(QParameter
    #      *parameter)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender17QRenderPassFilter15removeParameterEPNS_10QP'
        'arameterE',
        self._addressOf(parameter),
    )

  def d_func(self) -> Optional[Qt3DRender.QRenderPassFilterPrivate]:
    """
    Calls Qt's 'QRenderPassFilterPrivate
    *Qt3DRender::QRenderPassFilter::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderpassfilter.html#d_func

    Returns
    -------

    Optional[Qt3DRender.QRenderPassFilterPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRenderPassFilterPrivate *Qt3DRender::QRenderPassFilter::d_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender17QRenderPassFilter6d_funcEv',
    )
    return Qt3DRender.QRenderPassFilterPrivate._cuteAt(address)
