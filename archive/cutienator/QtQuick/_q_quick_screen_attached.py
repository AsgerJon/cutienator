"""
QQuickScreenAttached binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickscreen_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickScreenAttached to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from . import QQuickScreenInfo

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QScreen
  from . import QQuickWindow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickWindow = WAIT['QQuickWindow']
  QScreen = WAIT['QScreen']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickScreenAttached(QQuickScreenInfo):
  """
  The cute side of Qt's QQuickScreenAttached: a plain Python object standing
  in front of one C++ QQuickScreenAttached.

  It is built on the cute 'QQuickScreenInfo', as Qt's QQuickScreenAttached is
  built on Qt's QQuickScreenInfo, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickScreenAttached that has a ritual and that
  Python can call so far, 5 names in all: 'metaObject', 'tr', 'angleBetween',
  'windowChanged', 'screenChanged'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickScreenAttached that Python can
  read are attributes, 2 in all: 'm_window', 'm_attachee'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickScreenAttached::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickScreenAttached::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'void QQuickScreenAttached::qt_qmlMarker_anonymous()': one of Qt's
    own inner workings.

  What has no ritual
  ------------------

  2 of the 11 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickScreenAttached is created at the first use, not by
    'QQuickScreenAttached(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickScreenAttached.
  - Qt tells when it has removed the C++ QQuickScreenAttached. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuickScreenAttached, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QQuickScreenAttached::QmlIsAnonymous' of Qt, with the 1 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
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
    Calls Qt's 'QString QQuickScreenAttached::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickscreenattached.html#tr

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
    #  QString QQuickScreenAttached::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN20QQuickScreenAttached2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickScreenAttached'

  #  What C++ makes a QQuickScreenAttached of, unasked, where a
  #  QQuickScreenAttached is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQuickScreenAttached is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickScreenAttached, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_window = Field()
  m_attachee = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_window.GET
  def _getM_window(self) -> Optional[QQuickWindow]:
    """
    Reads Qt's data member 'QQuickWindow * QQuickScreenAttached::m_window'.
    """
    #  reads the data member QQuickWindow * QQuickScreenAttached::m_window
    address = self.uglySide.call(
        'ritual_get_20QQuickScreenAttached8m_window',
    )
    from . import QQuickWindow
    return QQuickWindow._cuteAt(address)

  @m_attachee.GET
  def _getM_attachee(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuickScreenAttached::m_attachee'.
    """
    #  reads the data member QQuickItem * QQuickScreenAttached::m_attachee
    address = self.uglySide.call(
        'ritual_get_20QQuickScreenAttached10m_attachee',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickScreenAttached::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscreenattached.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickScreenAttached::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20QQuickScreenAttached10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_window.SET
  def _setM_window(self, value: QQuickWindow) -> None:
    """
    Writes Qt's data member 'QQuickWindow * QQuickScreenAttached::m_window'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickWindow
    if not isinstance(value, (QQuickWindow, NoneType)):
      raise TypeException('m_window', value, QQuickWindow, NoneType)
    #  writes the data member QQuickWindow * QQuickScreenAttached::m_window
    self.uglySide.call(
        'ritual_set_20QQuickScreenAttached8m_window', self._addressOf(value),
    )

  @m_attachee.SET
  def _setM_attachee(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem * QQuickScreenAttached::m_attachee'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('m_attachee', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuickScreenAttached::m_attachee
    self.uglySide.call(
        'ritual_set_20QQuickScreenAttached10m_attachee',
        self._addressOf(value),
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

  @overload(QObject)
  @overload(NoneType)
  def __init__(self, attachee: Optional[QObject]) -> None:
    """
    Notes what was given, for Qt's
    'QQuickScreenAttached::QQuickScreenAttached(QObject *attachee)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscreenattached.html#QQuickScreenAttached

    Parameters
    ----------

    attachee : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuickScreenAttached::QQuickScreenAttached(QObject *attachee)
    self._noteCreation(QQuickScreenAttached, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN20QQuickScreenAttachedC1EP7QObject',
        self._addressOf(attachee, 'QObject'),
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

  @overload(int, int)
  def angleBetween(self, a: int, b: int) -> int:
    """
    Calls Qt's 'int QQuickScreenAttached::angleBetween(int a, int b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscreenattached.html#angleBetween

    Parameters
    ----------

    a : int
      Passed on as it is.

    b : int
      Passed on as it is.
    """
    #  int QQuickScreenAttached::angleBetween(int a, int b)
    return self.uglySide.call(
        'ritual_ZN20QQuickScreenAttached12angleBetweenEii', a, b,
    )

  @overload(QQuickWindow)
  @overload(NoneType)
  def windowChanged(self, c: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QQuickScreenAttached::windowChanged(QQuickWindow *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscreenattached.html#windowChanged

    Parameters
    ----------

    c : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickScreenAttached::windowChanged(QQuickWindow *a0)
    self.uglySide.call(
        'ritual_ZN20QQuickScreenAttached13windowChangedEP12QQuickWindow',
        self._addressOf(c),
    )

  @overload(QScreen)
  @overload(NoneType)
  def screenChanged(self, screen: Optional[QScreen]) -> None:
    """
    Calls Qt's 'void QQuickScreenAttached::screenChanged(QScreen *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscreenattached.html#screenChanged

    Parameters
    ----------

    screen : Optional[QScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickScreenAttached::screenChanged(QScreen *a0)
    self.uglySide.call(
        'ritual_ZN20QQuickScreenAttached13screenChangedEP7QScreen',
        self._addressOf(screen),
    )
