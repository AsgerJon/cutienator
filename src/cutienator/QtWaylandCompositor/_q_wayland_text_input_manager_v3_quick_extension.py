"""
QWaylandTextInputManagerV3QuickExtension binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qwaylandcompositorquickextensions_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QWaylandTextInputManagerV3QuickExtension to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import QList
from . import QWaylandTextInputManagerV3

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWaylandTextInputManagerV3QuickExtension(QWaylandTextInputManagerV3):
  """
  The cute side of Qt's QWaylandTextInputManagerV3QuickExtension: a plain
  Python object standing in front of one C++
  QWaylandTextInputManagerV3QuickExtension.

  It is built on the cute 'QWaylandTextInputManagerV3', as Qt's
  QWaylandTextInputManagerV3QuickExtension is built on Qt's
  QWaylandTextInputManagerV3, and has everything that class has. Qt's
  QWaylandTextInputManagerV3QuickExtension is built on Qt's QQmlParserStatus
  as well, which is not reflected.

  What exists
  -----------

  Every function of Qt's QWaylandTextInputManagerV3QuickExtension that has a
  ritual and that Python can call so far, 4 names in all: 'metaObject', 'tr',
  'classBegin', 'componentComplete'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's
  QWaylandTextInputManagerV3QuickExtension that Python can read are
  attributes, 1 in all: 'm_objects'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWaylandTextInputManagerV3QuickExtension::qt_metacast(const
    char *a0)': one of Qt's own inner workings.
  - Qt's 'int
    QWaylandTextInputManagerV3QuickExtension::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQmlListProperty<QObject>
    QWaylandTextInputManagerV3QuickExtension::data()': gives a type Python
    has no way to take yet.

  What has no ritual
  ------------------

  2 of the 10 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QWaylandTextInputManagerV3QuickExtension is created at the first
    use, not by 'QWaylandTextInputManagerV3QuickExtension(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWaylandTextInputManagerV3QuickExtension.
  - Each name of Qt's QWaylandTextInputManagerV3QuickExtension that has no
    cute function yet, 'data', holds a function that raises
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
    Calls Qt's 'QString QWaylandTextInputManagerV3QuickExtension::tr(const
    char *s, const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinputmanagerv3quickextension.html#tr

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
    #  QString QWaylandTextInputManagerV3QuickExtension::tr(const char *s,
    #      const char *c, int n)
    return Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN40QWaylandTextInputManagerV3QuickExtension2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWaylandTextInputManagerV3QuickExtension'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWaylandTextInputManagerV3QuickExtension, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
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
    QWaylandTextInputManagerV3QuickExtension::m_objects' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QWaylandTextInputManagerV3QuickExtension. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QObject *>
    #      QWaylandTextInputManagerV3QuickExtension::m_objects
    address = self.uglySide.call(
        'ritual_get_40QWaylandTextInputManagerV3QuickExtension9m_objects',
    )
    from ..QtCore import QObject
    return QList[QObject]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QWaylandTextInputManagerV3QuickExtension::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinputmanagerv3quickextension.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject
    #      *QWaylandTextInputManagerV3QuickExtension::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK40QWaylandTextInputManagerV3QuickExtension10metaObjectEv',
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
    QWaylandTextInputManagerV3QuickExtension::m_objects'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if isinstance(value, (list, tuple)):
      value = QList[QObject](value)
    if not isinstance(value, QList[QObject]):
      raise TypeException('m_objects', value, QList[QObject])
    #  writes the data member QList<QObject *>
    #      QWaylandTextInputManagerV3QuickExtension::m_objects
    self.uglySide.call(
        'ritual_set_40QWaylandTextInputManagerV3QuickExtension9m_objects',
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
    'QWaylandTextInputManagerV3QuickExtension::
    QWaylandTextInputManagerV3QuickExtension()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinputmanagerv3quickextension.html
    """
    #  QWaylandTextInputManagerV3QuickExtension::
    #      QWaylandTextInputManagerV3QuickExtension()
    self._noteCreation(
        QWaylandTextInputManagerV3QuickExtension, lambda: Rituals.callFrom(
            'QtWaylandCompositor',
            'ritual_ZN40QWaylandTextInputManagerV3QuickExtensionC1Ev',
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

  def classBegin(self) -> None:
    """
    Calls Qt's 'void QWaylandTextInputManagerV3QuickExtension::classBegin()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinputmanagerv3quickextension.html
    """
    #  void QWaylandTextInputManagerV3QuickExtension::classBegin()
    ritual = (
        'ritual_ZN40QWaylandTextInputManagerV3QuickExtension10classBeginEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN40QWaylandTextInputManagerV3QuickExtension10classBe'
          'ginEv')
    self.uglySide.call(ritual)

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void
    QWaylandTextInputManagerV3QuickExtension::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinputmanagerv3quickextension.html
    """
    #  void QWaylandTextInputManagerV3QuickExtension::componentComplete()
    ritual = (
        'ritual_ZN40QWaylandTextInputManagerV3QuickExtension17componentComp'
        'leteEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN40QWaylandTextInputManagerV3QuickExtension17compone'
          'ntCompleteEv')
    self.uglySide.call(ritual)

  @staticmethod
  def data(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QObject>
    QWaylandTextInputManagerV3QuickExtension::data()': gives a type Python
    has no way to take yet.
    """
    raise NotImplementedError(
        "'QWaylandTextInputManagerV3QuickExtension.data' has no cute "
        "function yet. Qt's 'QQmlListProperty<QObject> "
        "QWaylandTextInputManagerV3QuickExtension::data()': gives a type "
        "Python has no way to take yet.")
