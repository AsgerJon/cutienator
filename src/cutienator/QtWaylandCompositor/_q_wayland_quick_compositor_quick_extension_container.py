"""
QWaylandQuickCompositorQuickExtensionContainer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qwaylandcompositorquickextensions_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QWaylandQuickCompositorQuickExtensionContainer to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QWaylandQuickCompositor

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from . import QWaylandCompositorExtension
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWaylandCompositorExtension = WAIT['QWaylandCompositorExtension']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWaylandQuickCompositorQuickExtensionContainer(QWaylandQuickCompositor):
  """
  The cute side of Qt's QWaylandQuickCompositorQuickExtensionContainer: a
  plain Python object standing in front of one C++
  QWaylandQuickCompositorQuickExtensionContainer.

  It is built on the cute 'QWaylandQuickCompositor', as Qt's
  QWaylandQuickCompositorQuickExtensionContainer is built on Qt's
  QWaylandQuickCompositor, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWaylandQuickCompositorQuickExtensionContainer that
  has a ritual and that Python can call so far, 6 names in all: 'metaObject',
  'tr', 'countFunction', 'atFunction', 'append_extension', 'clearFunction'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QWaylandQuickCompositorQuickExtensionContainer that Python can read
  are attributes, 1 in all: 'm_objects'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    *QWaylandQuickCompositorQuickExtensionContainer::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int QWaylandQuickCompositorQuickExtensionContainer::qt_metacall(
    QMetaObject::Call a0, int a1, void **a2)': one of Qt's own inner
    workings.
  - Qt's 'QQmlListProperty<QObject>
    QWaylandQuickCompositorQuickExtensionContainer::data()': gives a type
    Python has no way to take yet.
  - Qt's 'QQmlListProperty<QWaylandCompositorExtension>
    QWaylandQuickCompositorQuickExtensionContainer::extensions()': gives a
    type Python has no way to take yet.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QWaylandQuickCompositorQuickExtensionContainer is created at the
    first use, not by 'QWaylandQuickCompositorQuickExtensionContainer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    QWaylandQuickCompositorQuickExtensionContainer.
  - Qt tells when it has removed the C++
    QWaylandQuickCompositorQuickExtensionContainer. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Each name of Qt's QWaylandQuickCompositorQuickExtensionContainer that has
    no cute function yet, 'data', holds a function that raises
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
    Calls Qt's 'QString
    QWaylandQuickCompositorQuickExtensionContainer::tr(const char *s, const
    char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickcompositorquickextensioncontainer.html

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
    #  QString QWaylandQuickCompositorQuickExtensionContainer::tr(const char
    #      *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN46QWaylandQuickCompositorQuickExtensionContainer2trEPKcS1'
        '_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def countFunction(list: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QWaylandQuickCompositorQuickExtensionContainer::countFunction(
    QQmlListProperty<QWaylandCompositorExtension> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickcompositorquickextensioncontainer.html

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QWaylandCompositorExtension>', which
      no cute class stands for, as a number: an int, passed on as it is. None
      is passed on as no address.
    """
    #  qsizetype
    #      QWaylandQuickCompositorQuickExtensionContainer::countFunction(
    #      QQmlListProperty<QWaylandCompositorExtension> *list)
    return Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN46QWaylandQuickCompositorQuickExtensionContainer13countFu'
        'nctionEP16QQmlListPropertyI27QWaylandCompositorExtensionE',
        list,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def atFunction(
      list: Optional[int],
      index: int,
  ) -> Optional[QWaylandCompositorExtension]:
    """
    Calls Qt's 'QWaylandCompositorExtension
    *QWaylandQuickCompositorQuickExtensionContainer::atFunction(
    QQmlListProperty<QWaylandCompositorExtension> *list, qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickcompositorquickextensioncontainer.html

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QWaylandCompositorExtension>', which
      no cute class stands for, as a number: an int, passed on as it is. None
      is passed on as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QWaylandCompositorExtension]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandCompositorExtension
    #      *QWaylandQuickCompositorQuickExtensionContainer::atFunction(
    #      QQmlListProperty<QWaylandCompositorExtension> *list, qsizetype
    #      index)
    address = Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN46QWaylandQuickCompositorQuickExtensionContainer10atFunct'
        'ionEP16QQmlListPropertyI27QWaylandCompositorExtensionEx',
        list, index,
    )
    from . import QWaylandCompositorExtension
    return QWaylandCompositorExtension._cuteAt(address)

  @staticmethod
  @overload(int, QWaylandCompositorExtension)
  @overload(int, NoneType)
  @overload(NoneType, QWaylandCompositorExtension)
  @overload(NoneType, NoneType)
  def append_extension(
      list: Optional[int],
      extension: Optional[QWaylandCompositorExtension],
  ) -> None:
    """
    Calls Qt's 'void
    QWaylandQuickCompositorQuickExtensionContainer::append_extension(
    QQmlListProperty<QWaylandCompositorExtension> *list,
    QWaylandCompositorExtension *extension)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickcompositorquickextensioncontainer.html

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QWaylandCompositorExtension>', which
      no cute class stands for, as a number: an int, passed on as it is. None
      is passed on as no address.

    extension : Optional[QWaylandCompositorExtension]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWaylandQuickCompositorQuickExtensionContainer::append_extension(
    #      QQmlListProperty<QWaylandCompositorExtension> *list,
    #      QWaylandCompositorExtension *extension)
    Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN46QWaylandQuickCompositorQuickExtensionContainer16append_'
        'extensionEP16QQmlListPropertyI27QWaylandCompositorExtensionEPS1_',
        list, CuteMixin._addressOf(extension),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def clearFunction(list: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QWaylandQuickCompositorQuickExtensionContainer::clearFunction(
    QQmlListProperty<QWaylandCompositorExtension> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickcompositorquickextensioncontainer.html

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QWaylandCompositorExtension>', which
      no cute class stands for, as a number: an int, passed on as it is. None
      is passed on as no address.
    """
    #  void QWaylandQuickCompositorQuickExtensionContainer::clearFunction(
    #      QQmlListProperty<QWaylandCompositorExtension> *list)
    Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN46QWaylandQuickCompositorQuickExtensionContainer13clearFu'
        'nctionEP16QQmlListPropertyI27QWaylandCompositorExtensionE',
        list,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWaylandQuickCompositorQuickExtensionContainer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWaylandQuickCompositorQuickExtensionContainer,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_objects = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_objects.GET
  def _getM_objects(self) -> QList[QObject]:
    """
    Reads Qt's data member 'QList<QObject *>
    QWaylandQuickCompositorQuickExtensionContainer::m_objects' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QWaylandQuickCompositorQuickExtensionContainer. It keeps
    this object alive while it is held.
    """
    #  reads the data member QList<QObject *>
    #      QWaylandQuickCompositorQuickExtensionContainer::m_objects
    address = self.uglySide.call(
        'ritual_get_46QWaylandQuickCompositorQuickExtensionContainer9m_obje'
        'cts',
    )
    return QList[QObject]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QWaylandQuickCompositorQuickExtensionContainer::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickcompositorquickextensioncontainer.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject
    #      *QWaylandQuickCompositorQuickExtensionContainer::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK46QWaylandQuickCompositorQuickExtensionContainer10metaOb'
        'jectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_objects.SET
  def _setM_objects(self, value: QList[QObject]) -> None:
    """
    Writes Qt's data member 'QList<QObject *>
    QWaylandQuickCompositorQuickExtensionContainer::m_objects'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QObject](value)
    if not isinstance(value, QList[QObject]):
      raise TypeException('m_objects', value, QList[QObject])
    #  writes the data member QList<QObject *>
    #      QWaylandQuickCompositorQuickExtensionContainer::m_objects
    self.uglySide.call(
        'ritual_set_46QWaylandQuickCompositorQuickExtensionContainer9m_obje'
        'cts',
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QWaylandQuickCompositorQuickExtensionContainer::
    QWaylandQuickCompositorQuickExtensionContainer()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickcompositorquickextensioncontainer.html
    """
    #  QWaylandQuickCompositorQuickExtensionContainer::
    #      QWaylandQuickCompositorQuickExtensionContainer()
    self._noteCreation(
        QWaylandQuickCompositorQuickExtensionContainer,
        lambda: Rituals.callFrom(
            'QtWaylandCompositor',
            'ritual_ZN46QWaylandQuickCompositorQuickExtensionContainerC1Ev',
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

  @staticmethod
  def data(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QObject>
    QWaylandQuickCompositorQuickExtensionContainer::data()': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QWaylandQuickCompositorQuickExtensionContainer.data' has no cute "
        "function yet. Qt's 'QQmlListProperty<QObject> "
        "QWaylandQuickCompositorQuickExtensionContainer::data()': gives a "
        "type Python has no way to take yet.")
