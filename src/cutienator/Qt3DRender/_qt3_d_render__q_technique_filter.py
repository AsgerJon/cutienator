"""
Qt3DRender::QTechniqueFilter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/qtechniquefilter.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTechniqueFilter(Qt3DRender.QFrameGraphNode):
  """
  The cute side of Qt's Qt3DRender::QTechniqueFilter: a plain Python object
  standing in front of one C++ Qt3DRender::QTechniqueFilter.

  It is built on the cute 'Qt3DRender::QFrameGraphNode', as Qt's
  Qt3DRender::QTechniqueFilter is built on Qt's Qt3DRender::QFrameGraphNode,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QTechniqueFilter that has a ritual and
  that Python can call so far, 7 names in all: 'metaObject', 'tr',
  'addMatch', 'removeMatch', 'addParameter', 'removeParameter', 'd_func'. It
  can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DRender::QTechniqueFilter::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int Qt3DRender::QTechniqueFilter::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'Qt3DRender::QTechniqueFilter::~QTechniqueFilter()': the destructor:
    Python never removes a C++ Qt3DRender::QTechniqueFilter.
  - Qt's 'QList<QFilterKey *> Qt3DRender::QTechniqueFilter::matchAll()
    const': gives a type Python has no way to take yet.
  - Qt's 'QList<QParameter *> Qt3DRender::QTechniqueFilter::parameters()
    const': gives a type Python has no way to take yet.
  - Qt's 'const QTechniqueFilterPrivate
    *Qt3DRender::QTechniqueFilter::d_func() const': takes in Python what
    'QTechniqueFilterPrivate *Qt3DRender::QTechniqueFilter::d_func()' takes.

  What has no ritual
  ------------------

  2 of the 17 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ Qt3DRender::QTechniqueFilter is created at the first use, not by
    'Qt3DRender::QTechniqueFilter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QTechniqueFilter.
  - Qt tells when it has removed the C++ Qt3DRender::QTechniqueFilter. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's Qt3DRender::QTechniqueFilter that has no cute function
    yet, 'matchAll', 'parameters', holds a function that raises
    'NotImplementedError', and its docstring says why.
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
    Calls Qt's 'QString Qt3DRender::QTechniqueFilter::tr(const char *s, const
    char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtechniquefilter.html#tr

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
    #  QString Qt3DRender::QTechniqueFilter::tr(const char *s, const char *c,
    #      int n)
    return Rituals.call(
        'ritual_ZN10Qt3DRender16QTechniqueFilter2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QTechniqueFilter'

  #  What C++ makes a Qt3DRender::QTechniqueFilter of, unasked, where a
  #  Qt3DRender::QTechniqueFilter is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a Qt3DRender::QTechniqueFilter is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('Qt3DRender.QTechniqueFilterPrivate',)

  #  A C++ Qt3DRender::QTechniqueFilter Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QTechniqueFilter'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Qt3DRender::QTechniqueFilter::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtechniquefilter.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DRender::QTechniqueFilter::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender16QTechniqueFilter10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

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
    'Qt3DRender::QTechniqueFilter::QTechniqueFilter(Qt3DCore::QNode
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtechniquefilter.html#QTechniqueFilter

    Parameters
    ----------

    parent : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DRender::QTechniqueFilter::QTechniqueFilter(Qt3DCore::QNode
    #      *parent)
    self._noteCreation(QTechniqueFilter, lambda: Rituals.call(
        'ritual_ZN10Qt3DRender16QTechniqueFilterC1EPN8Qt3DCore5QNodeE',
        self._addressOf(parent),
    ))

  @overload(WAIT['Qt3DRender.QTechniqueFilterPrivate'])
  @overload(WAIT['Qt3DRender.QTechniqueFilterPrivate'], Qt3DCore.QNode)
  @overload(WAIT['Qt3DRender.QTechniqueFilterPrivate'], NoneType)
  def __init__(
      self,
      dd: Qt3DRender.QTechniqueFilterPrivate,
      parent: Optional[Qt3DCore.QNode] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QTechniqueFilter::QTechniqueFilter(QTechniqueFilterPrivate
    &dd, Qt3DCore::QNode *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtechniquefilter.html#QTechniqueFilter

    Parameters
    ----------

    dd : Qt3DRender.QTechniqueFilterPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DRender::QTechniqueFilter::QTechniqueFilter(QTechniqueFilterPrivate
    #      &dd, Qt3DCore::QNode *parent)
    self._noteCreation(QTechniqueFilter, lambda: Rituals.call(
        'ritual_ZN10Qt3DRender16QTechniqueFilterC1ERNS_23QTechniqueFilterPr'
        'ivateEPN8Qt3DCore5QNodeE',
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
    Calls Qt's 'void Qt3DRender::QTechniqueFilter::addMatch(QFilterKey
    *filterKey)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtechniquefilter.html#addMatch

    Parameters
    ----------

    filterKey : Optional[Qt3DRender.QFilterKey]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::QTechniqueFilter::addMatch(QFilterKey *filterKey)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender16QTechniqueFilter8addMatchEPNS_10QFilterKeyE',
        self._addressOf(filterKey),
    )

  @overload(WAIT['Qt3DRender.QFilterKey'])
  @overload(NoneType)
  def removeMatch(self, filterKey: Optional[Qt3DRender.QFilterKey]) -> None:
    """
    Calls Qt's 'void Qt3DRender::QTechniqueFilter::removeMatch(QFilterKey
    *filterKey)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtechniquefilter.html#removeMatch

    Parameters
    ----------

    filterKey : Optional[Qt3DRender.QFilterKey]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::QTechniqueFilter::removeMatch(QFilterKey *filterKey)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender16QTechniqueFilter11removeMatchEPNS_10QFilter'
        'KeyE',
        self._addressOf(filterKey),
    )

  @overload(WAIT['Qt3DRender.QParameter'])
  @overload(NoneType)
  def addParameter(self, p: Optional[Qt3DRender.QParameter]) -> None:
    """
    Calls Qt's 'void Qt3DRender::QTechniqueFilter::addParameter(QParameter
    *p)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtechniquefilter.html#addParameter

    Parameters
    ----------

    p : Optional[Qt3DRender.QParameter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::QTechniqueFilter::addParameter(QParameter *p)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender16QTechniqueFilter12addParameterEPNS_10QParam'
        'eterE',
        self._addressOf(p),
    )

  @overload(WAIT['Qt3DRender.QParameter'])
  @overload(NoneType)
  def removeParameter(self, p: Optional[Qt3DRender.QParameter]) -> None:
    """
    Calls Qt's 'void Qt3DRender::QTechniqueFilter::removeParameter(QParameter
    *p)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtechniquefilter.html#removeParameter

    Parameters
    ----------

    p : Optional[Qt3DRender.QParameter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::QTechniqueFilter::removeParameter(QParameter *p)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender16QTechniqueFilter15removeParameterEPNS_10QPa'
        'rameterE',
        self._addressOf(p),
    )

  def d_func(self) -> Optional[Qt3DRender.QTechniqueFilterPrivate]:
    """
    Calls Qt's 'QTechniqueFilterPrivate
    *Qt3DRender::QTechniqueFilter::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtechniquefilter.html#d_func

    Returns
    -------

    Optional[Qt3DRender.QTechniqueFilterPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTechniqueFilterPrivate *Qt3DRender::QTechniqueFilter::d_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender16QTechniqueFilter6d_funcEv',
    )
    return Qt3DRender.QTechniqueFilterPrivate._cuteAt(address)

  @staticmethod
  def matchAll(*__, **_) -> Never:
    """
    Qt's 'QList<QFilterKey *> Qt3DRender::QTechniqueFilter::matchAll()
    const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.QTechniqueFilter.matchAll' has no cute function yet. "
        "Qt's 'QList<QFilterKey *> Qt3DRender::QTechniqueFilter::matchAll() "
        "const': gives a type Python has no way to take yet.")

  @staticmethod
  def parameters(*__, **_) -> Never:
    """
    Qt's 'QList<QParameter *> Qt3DRender::QTechniqueFilter::parameters()
    const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.QTechniqueFilter.parameters' has no cute function yet. "
        "Qt's 'QList<QParameter *> "
        "Qt3DRender::QTechniqueFilter::parameters() const': gives a type "
        "Python has no way to take yet.")
