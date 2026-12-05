"""
QQuickPathSvg binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickpath_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickPathSvg to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from . import QQuickCurve

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QPainterPath
  from . import QQuickPathData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainterPath = WAIT['QPainterPath']
  QQuickPathData = WAIT['QQuickPathData']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickPathSvg(QQuickCurve):
  """
  The cute side of Qt's QQuickPathSvg: a plain Python object standing in
  front of one C++ QQuickPathSvg.

  It is built on the cute 'QQuickCurve', as Qt's QQuickPathSvg is built on
  Qt's QQuickCurve, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickPathSvg that has a ritual and that Python can
  call so far, 6 names in all: 'metaObject', 'tr', 'path', 'setPath',
  'addToPath', 'pathChanged'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickPathSvg that Python can read are
  attributes, 1 in all: '_path'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickPathSvg::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QQuickPathSvg::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 11 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickPathSvg is created at the first use, not by
    'QQuickPathSvg(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickPathSvg.
  - Qt tells when it has removed the C++ QQuickPathSvg. Every call on the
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
    Calls Qt's 'QString QQuickPathSvg::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathsvg.html#tr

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
    #  QString QQuickPathSvg::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN13QQuickPathSvg2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPathSvg'
  #  The signals Qt declares in QQuickPathSvg, by name; 'MetaCute' makes each
  #  a 'Signal'.
  __qt_signals__ = ('pathChanged',)

  #  What C++ makes a QQuickPathSvg of, unasked, where a QQuickPathSvg is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QQuickPathSvg is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickPathSvg, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  _path = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_path.GET
  def _getPath(self) -> str:
    """
    Reads Qt's data member 'QString QQuickPathSvg::_path'.
    """
    #  reads the data member QString QQuickPathSvg::_path
    return self.uglySide.call('ritual_get_13QQuickPathSvg5_path')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickPathSvg::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathsvg.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickPathSvg::metaObject() const
    address = self.uglySide.call('ritual_ZNK13QQuickPathSvg10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def path(self) -> str:
    """
    Calls Qt's 'QString QQuickPathSvg::path() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathsvg.html#path

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickPathSvg::path() const
    return self.uglySide.call('ritual_ZNK13QQuickPathSvg4pathEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_path.SET
  def _setPath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickPathSvg::_path'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('_path', value, str)
    #  writes the data member QString QQuickPathSvg::_path
    self.uglySide.call('ritual_set_13QQuickPathSvg5_path', value)

  @overload(str)
  def setPath(self, path: str) -> None:
    """
    Calls Qt's 'void QQuickPathSvg::setPath(const QString &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathsvg.html#setPath

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickPathSvg::setPath(const QString &path)
    self.uglySide.call('ritual_ZN13QQuickPathSvg7setPathERK7QString', path)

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
    Notes what was given, for Qt's 'QQuickPathSvg::QQuickPathSvg(QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathsvg.html#QQuickPathSvg

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickPathSvg::QQuickPathSvg(QObject *parent)
    self._noteCreation(QQuickPathSvg, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN13QQuickPathSvgC1EP7QObject',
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
    Calls Qt's 'void QQuickPathSvg::addToPath(QPainterPath &path, const
    QQuickPathData &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathsvg.html#addToPath

    Parameters
    ----------

    path : QPainterPath
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    a1 : QQuickPathData
      Passed on as a value: Qt reads the C++ QQuickPathData, which stays
      Python's own.
    """
    #  void QQuickPathSvg::addToPath(QPainterPath &path, const QQuickPathData
    #      &a1)
    ritual = (
        'ritual_ZN13QQuickPathSvg9addToPathER12QPainterPathRK14QQuickPathDa'
        'ta')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13QQuickPathSvg9addToPathER12QPainterPathRK14QQuick'
          'PathData')
    self.uglySide.call(ritual, self._addressOf(path), self._valueOf(a1))

  def pathChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPathSvg::pathChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathsvg.html#pathChanged
    """
    #  void QQuickPathSvg::pathChanged()
    self.uglySide.call('ritual_ZN13QQuickPathSvg11pathChangedEv')
