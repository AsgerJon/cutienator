"""
QQuickListViewAttached binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquicklistview_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickListViewAttached to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from . import QQuickItemViewAttached

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QQuickListView
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickListView = WAIT['QQuickListView']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickListViewAttached(QQuickItemViewAttached):
  """
  The cute side of Qt's QQuickListViewAttached: a plain Python object
  standing in front of one C++ QQuickListViewAttached.

  It is built on the cute 'QQuickItemViewAttached', as Qt's
  QQuickListViewAttached is built on Qt's QQuickItemViewAttached, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickListViewAttached that has a ritual and that
  Python can call so far, 4 names in all: 'metaObject', 'tr', 'view',
  'setView'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's QQuickListViewAttached that Python can read are attributes,
  2 in all: 'm_sectionItem', 'm_view'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickListViewAttached::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickListViewAttached::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuickListViewAttached::~QQuickListViewAttached()': the destructor:
    Python never removes a C++ QQuickListViewAttached.
  - Qt's 'writes the data member QPointer<QQuickItem>
    QQuickListViewAttached::m_sectionItem': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickListView>
    QQuickListViewAttached::m_view': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  2 of the 10 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickListViewAttached is created at the first use, not by
    'QQuickListViewAttached(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickListViewAttached.
  - Qt tells when it has removed the C++ QQuickListViewAttached. Every call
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
    Calls Qt's 'QString QQuickListViewAttached::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicklistviewattached.html#tr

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
    #  QString QQuickListViewAttached::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN22QQuickListViewAttached2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickListViewAttached'

  #  What C++ makes a QQuickListViewAttached of, unasked, where a
  #  QQuickListViewAttached is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQuickListViewAttached is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ QQuickListViewAttached Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickListViewAttached'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickListViewAttached, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_sectionItem = Field()
  m_view = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sectionItem.GET
  def _getM_sectionItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QPointer<QQuickItem>
    QQuickListViewAttached::m_sectionItem'.
    """
    #  reads the data member QPointer<QQuickItem>
    #      QQuickListViewAttached::m_sectionItem
    address = self.uglySide.call(
        'ritual_get_22QQuickListViewAttached13m_sectionItem',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @m_view.GET
  def _getM_view(self) -> Optional[QQuickListView]:
    """
    Reads Qt's data member 'QPointer<QQuickListView>
    QQuickListViewAttached::m_view'.
    """
    #  reads the data member QPointer<QQuickListView>
    #      QQuickListViewAttached::m_view
    address = self.uglySide.call(
        'ritual_get_22QQuickListViewAttached6m_view',
    )
    from . import QQuickListView
    return QQuickListView._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickListViewAttached::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklistviewattached.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickListViewAttached::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK22QQuickListViewAttached10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def view(self) -> Optional[QQuickListView]:
    """
    Calls Qt's 'QQuickListView *QQuickListViewAttached::view() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicklistviewattached.html#view

    Returns
    -------

    Optional[QQuickListView]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickListView *QQuickListViewAttached::view() const
    address = self.uglySide.call('ritual_ZNK22QQuickListViewAttached4viewEv')
    from . import QQuickListView
    return QQuickListView._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQuickListView)
  @overload(NoneType)
  def setView(self, view: Optional[QQuickListView]) -> None:
    """
    Calls Qt's 'void QQuickListViewAttached::setView(QQuickListView *view)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklistviewattached.html#setView

    Parameters
    ----------

    view : Optional[QQuickListView]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickListViewAttached::setView(QQuickListView *view)
    self.uglySide.call(
        'ritual_ZN22QQuickListViewAttached7setViewEP14QQuickListView',
        self._addressOf(view),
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
  def __init__(self, parent: Optional[QObject]) -> None:
    """
    Notes what was given, for Qt's
    'QQuickListViewAttached::QQuickListViewAttached(QObject *parent)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklistviewattached.html#QQuickListViewAttached

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuickListViewAttached::QQuickListViewAttached(QObject *parent)
    self._noteCreation(QQuickListViewAttached, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN22QQuickListViewAttachedC1EP7QObject',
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
