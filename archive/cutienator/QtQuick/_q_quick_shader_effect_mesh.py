"""
QQuickShaderEffectMesh binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickshadereffectmesh_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickShaderEffectMesh to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QByteArray, QMetaObject, QObjectPrivate, QRectF
  from . import QSGGeometry
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QObjectPrivate = WAIT['QObjectPrivate']
  QRectF = WAIT['QRectF']
  QSGGeometry = WAIT['QSGGeometry']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickShaderEffectMesh(QObject):
  """
  The cute side of Qt's QQuickShaderEffectMesh: a plain Python object
  standing in front of one C++ QQuickShaderEffectMesh.

  It is built on the cute 'QObject', as Qt's QQuickShaderEffectMesh is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickShaderEffectMesh that has a ritual and that
  Python can call so far, 6 names in all: 'metaObject', 'tr',
  'validateAttributes', 'updateGeometry', 'log', 'geometryChanged'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickShaderEffectMesh::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickShaderEffectMesh::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'void QQuickShaderEffectMesh::qt_qmlMarker_uncreatable()': one of
    Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickShaderEffectMesh is created at the first use, not by
    'QQuickShaderEffectMesh(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickShaderEffectMesh.
  - Qt tells when it has removed the C++ QQuickShaderEffectMesh. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - A class of a program built on QQuickShaderEffectMesh writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  #  The enums Qt writes inside QQuickShaderEffectMesh, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QQuickShaderEffectMesh::QmlIsUncreatable' of Qt, with the 1
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    yes = Kee[int](1)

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
    Calls Qt's 'QString QQuickShaderEffectMesh::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshadereffectmesh.html#tr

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
    #  QString QQuickShaderEffectMesh::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN22QQuickShaderEffectMesh2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickShaderEffectMesh'
  #  The signals Qt declares in QQuickShaderEffectMesh, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('geometryChanged',)

  #  What C++ makes a QQuickShaderEffectMesh of, unasked, where a
  #  QQuickShaderEffectMesh is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQuickShaderEffectMesh is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject', 'QObjectPrivate',)

  #  A C++ QQuickShaderEffectMesh Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickShaderEffectMesh'

  #  The functions Qt calls itself that QQuickShaderEffectMesh is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'validateAttributes': (
          ('_ZN22QQuickShaderEffectMesh18validateAttributesERK5QListI10QByt'
           'eArrayEPi',
           ('bool', 'number', ''),
           (
               ('address', 'list', 'QList|QtCore:QByteArray'),
               ('address', 'number given back', 'int'),
           )),
      ),
      'updateGeometry': (
          ('_ZN22QQuickShaderEffectMesh14updateGeometryEP11QSGGeometryiiRK6'
           'QRectFS4_',
           ('address', 'address', 'QtQuick:QSGGeometry'),
           (
               ('address', 'address', 'QtQuick:QSGGeometry'),
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QRectF'),
               ('address', 'value', 'QtCore:QRectF'),
           )),
      ),
      'log': (
          ('_ZNK22QQuickShaderEffectMesh3logEv',
           ('address', 'text', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickShaderEffectMesh::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectmesh.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickShaderEffectMesh::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK22QQuickShaderEffectMesh10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def log(self) -> str:
    """
    Calls Qt's 'QString QQuickShaderEffectMesh::log() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshadereffectmesh.html#log

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickShaderEffectMesh::log() const
    ritual = 'ritual_ZNK22QQuickShaderEffectMesh3logEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK22QQuickShaderEffectMesh3logEv'
    return self.uglySide.call(ritual)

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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuickShaderEffectMesh::QQuickShaderEffectMesh(QObject *parent)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectmesh.html#QQuickShaderEffectMesh

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickShaderEffectMesh::QQuickShaderEffectMesh(QObject *parent)
    self._noteCreation(QQuickShaderEffectMesh, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN22QQuickShaderEffectMeshC1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(QObjectPrivate)
  @overload(QObjectPrivate, QObject)
  @overload(QObjectPrivate, NoneType)
  def __init__(
      self,
      dd: QObjectPrivate,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuickShaderEffectMesh::QQuickShaderEffectMesh(QObjectPrivate &dd,
    QObject *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectmesh.html#QQuickShaderEffectMesh

    Parameters
    ----------

    dd : QObjectPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickShaderEffectMesh::QQuickShaderEffectMesh(QObjectPrivate &dd,
    #      QObject *parent)
    self._noteCreation(QQuickShaderEffectMesh, lambda: Rituals.callFrom(
        'QtQuick',
        'ritual_ZN22QQuickShaderEffectMeshC1ER14QObjectPrivateP7QObject',
        self._addressOf(dd, 'QObjectPrivate'), self._addressOf(parent,
        'QObject'),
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

  @overload(QList[QByteArray])
  def validateAttributes(
      self,
      attributes: QList[QByteArray],
  ) -> Tuple[bool, int]:
    """
    Calls Qt's 'bool QQuickShaderEffectMesh::validateAttributes(const
    QList<QByteArray> &attributes, int *posIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectmesh.html#validateAttributes

    In Qt it is an abstract method: a class built on QQuickShaderEffectMesh
    writes it, and Qt calls what it wrote, in the shape of this function. It
    is no worktoy '@abstract': 'QQuickBorderImageMesh', 'QQuickGridMesh' and
    'QWavefrontMesh', built on QQuickShaderEffectMesh, write it anew taking
    other signatures, or none, which that would leave abstract. So a class of
    a program leaving it unwritten is made, and its C++ object answers Qt
    with what the type of the answer is made of from nothing.

    Parameters
    ----------

    attributes : QList[QByteArray]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'posIndex'.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QQuickShaderEffectMesh, as 'super().validateAttributes(attributes)': Qt
      has no 'validateAttributes' of its own to run.
    """
    #  bool QQuickShaderEffectMesh::validateAttributes(const
    #      QList<QByteArray> &attributes, int *posIndex)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QQuickShaderEffectMesh has no
      'validateAttributes' of its own: it is an abstract method, which
      '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    posIndex = ctypes.c_int()
    given = self.uglySide.call(
        'ritual_ZN22QQuickShaderEffectMesh18validateAttributesERK5QListI10Q'
        'ByteArrayEPi',
        self._valueOf(attributes), ctypes.addressof(posIndex),
    )
    return given, posIndex.value

  @overload(QSGGeometry, int, int, QRectF, QRectF)
  @overload(NoneType, int, int, QRectF, QRectF)
  @abstract
  def updateGeometry(
      self,
      geometry: Optional[QSGGeometry],
      attrCount: int,
      posIndex: int,
      srcRect: QRectF,
      rect: QRectF,
  ) -> Optional[QSGGeometry]:
    """
    Qt's 'QSGGeometry *QQuickShaderEffectMesh::updateGeometry(QSGGeometry
    *geometry, int attrCount, int posIndex, const QRectF &srcRect, const
    QRectF &rect)', an abstract method: a class built on
    QQuickShaderEffectMesh writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectmesh.html#updateGeometry

    Parameters
    ----------

    geometry : Optional[QSGGeometry]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    attrCount : int
      Passed on as it is.

    posIndex : int
      Passed on as it is.

    srcRect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    Returns
    -------

    Optional[QSGGeometry]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  def geometryChanged(self) -> None:
    """
    Calls Qt's 'void QQuickShaderEffectMesh::geometryChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectmesh.html#geometryChanged
    """
    #  void QQuickShaderEffectMesh::geometryChanged()
    self.uglySide.call(
        'ritual_ZN22QQuickShaderEffectMesh15geometryChangedEv',
    )
