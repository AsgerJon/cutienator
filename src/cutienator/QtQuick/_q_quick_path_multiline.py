"""
QQuickPathMultiline binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickpath_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickPathMultiline to be private: it declares the class in a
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
from . import QQuickCurve

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QPointF, QVariant
  from ..QtGui import QPainterPath
  from . import QQuickPathData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainterPath = WAIT['QPainterPath']
  QPointF = WAIT['QPointF']
  QQuickPathData = WAIT['QQuickPathData']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickPathMultiline(QQuickCurve):
  """
  The cute side of Qt's QQuickPathMultiline: a plain Python object standing
  in front of one C++ QQuickPathMultiline.

  It is built on the cute 'QQuickCurve', as Qt's QQuickPathMultiline is built
  on Qt's QQuickCurve, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickPathMultiline that has a ritual and that
  Python can call so far, 8 names in all: 'metaObject', 'tr', 'paths',
  'setPaths', 'start', 'addToPath', 'pathsChanged', 'startChanged'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickPathMultiline that Python can read are attributes, 1 in all:
  'm_paths'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickPathMultiline::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickPathMultiline::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  3 of the 15 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQuickPathMultiline is created at the first use, not by
    'QQuickPathMultiline(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickPathMultiline.
  - Qt tells when it has removed the C++ QQuickPathMultiline. Every call on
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
    Calls Qt's 'QString QQuickPathMultiline::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathmultiline.html#tr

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
    #  QString QQuickPathMultiline::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN19QQuickPathMultiline2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPathMultiline'
  #  The signals Qt declares in QQuickPathMultiline, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('pathsChanged', 'startChanged')

  #  What C++ makes a QQuickPathMultiline of, unasked, where a
  #  QQuickPathMultiline is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQuickPathMultiline is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickPathMultiline, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_paths = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_paths.GET
  def _getM_paths(self) -> QList[QList[QPointF]]:
    """
    Reads Qt's data member 'QList<QList<QPointF>>
    QQuickPathMultiline::m_paths' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickPathMultiline. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QList<QPointF>>
    #      QQuickPathMultiline::m_paths
    address = self.uglySide.call('ritual_get_19QQuickPathMultiline7m_paths')
    from ..QtCore import QPointF
    return QList[QList[QPointF]]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickPathMultiline::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathmultiline.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickPathMultiline::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK19QQuickPathMultiline10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def paths(self) -> QVariant:
    """
    Calls Qt's 'QVariant QQuickPathMultiline::paths() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathmultiline.html#paths

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQuickPathMultiline::paths() const
    address = self.uglySide.call('ritual_ZNK19QQuickPathMultiline5pathsEv')
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def start(self) -> QPointF:
    """
    Calls Qt's 'QPointF QQuickPathMultiline::start() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathmultiline.html#start

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QQuickPathMultiline::start() const
    address = self.uglySide.call('ritual_ZNK19QQuickPathMultiline5startEv')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_paths.SET
  def _setM_paths(self, value: QList[QList[QPointF]]) -> None:
    """
    Writes Qt's data member 'QList<QList<QPointF>>
    QQuickPathMultiline::m_paths'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if isinstance(value, (list, tuple)):
      value = QList[QList[QPointF]](value)
    if not isinstance(value, QList[QList[QPointF]]):
      raise TypeException('m_paths', value, QList[QList[QPointF]])
    #  writes the data member QList<QList<QPointF>>
    #      QQuickPathMultiline::m_paths
    self.uglySide.call(
        'ritual_set_19QQuickPathMultiline7m_paths', self._valueOf(value),
    )

  @overload(QVariant)
  def setPaths(self, paths: QVariant) -> None:
    """
    Calls Qt's 'void QQuickPathMultiline::setPaths(const QVariant &paths)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathmultiline.html#setPaths

    Parameters
    ----------

    paths : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QQuickPathMultiline::setPaths(const QVariant &paths)
    self.uglySide.call(
        'ritual_ZN19QQuickPathMultiline8setPathsERK8QVariant',
        self._valueOf(paths),
    )

  @overload(QList[QList[QPointF]])
  def setPaths(self, paths: QList[QList[QPointF]]) -> None:
    """
    Calls Qt's 'void QQuickPathMultiline::setPaths(const
    QList<QList<QPointF>> &paths)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathmultiline.html#setPaths

    Parameters
    ----------

    paths : QList[QList[QPointF]]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQuickPathMultiline::setPaths(const QList<QList<QPointF>> &paths)
    self.uglySide.call(
        'ritual_ZN19QQuickPathMultiline8setPathsERK5QListIS0_I7QPointFEE',
        self._valueOf(paths),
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
    'QQuickPathMultiline::QQuickPathMultiline(QObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathmultiline.html#QQuickPathMultiline

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickPathMultiline::QQuickPathMultiline(QObject *parent)
    self._noteCreation(QQuickPathMultiline, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN19QQuickPathMultilineC1EP7QObject',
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

  @overload(QPainterPath, QQuickPathData)
  def addToPath(self, path: QPainterPath, a1: QQuickPathData) -> None:
    """
    Calls Qt's 'void QQuickPathMultiline::addToPath(QPainterPath &path, const
    QQuickPathData &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathmultiline.html#addToPath

    Parameters
    ----------

    path : QPainterPath
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    a1 : QQuickPathData
      Passed on as a value: Qt reads the C++ QQuickPathData, which stays
      Python's own.
    """
    #  void QQuickPathMultiline::addToPath(QPainterPath &path, const
    #      QQuickPathData &a1)
    ritual = (
        'ritual_ZN19QQuickPathMultiline9addToPathER12QPainterPathRK14QQuick'
        'PathData')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickPathMultiline9addToPathER12QPainterPathRK14'
          'QQuickPathData')
    self.uglySide.call(ritual, self._addressOf(path), self._valueOf(a1))

  def pathsChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPathMultiline::pathsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathmultiline.html#pathsChanged
    """
    #  void QQuickPathMultiline::pathsChanged()
    self.uglySide.call('ritual_ZN19QQuickPathMultiline12pathsChangedEv')

  def startChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPathMultiline::startChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathmultiline.html#startChanged
    """
    #  void QQuickPathMultiline::startChanged()
    self.uglySide.call('ritual_ZN19QQuickPathMultiline12startChangedEv')
