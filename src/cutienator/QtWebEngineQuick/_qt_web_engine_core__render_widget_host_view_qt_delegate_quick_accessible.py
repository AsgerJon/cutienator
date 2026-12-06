"""
QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebengine_accessible_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible to
#  be private: it declares the class in a header it calls private. cutienator
#  does not care. Qt hands objects of the class out all the same, and a class
#  we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import WAIT
from ..occult import Rituals
from ..QtGui import QAccessible, QAccessibleInterface, QAccessibleObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
  from . import QQuickWebEngineView, QQuickWebEngineViewAccessible
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QQuickWebEngineView = WAIT['QQuickWebEngineView']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class RenderWidgetHostViewQtDelegateQuickAccessible(QAccessibleObject):
  """
  The cute side of Qt's
  QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible: a plain
  Python object standing in front of one C++
  QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible.

  It is built on the cute 'QAccessibleObject', as Qt's
  QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible is built on
  Qt's QAccessibleObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's
  QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible that has a
  ritual and that Python can call so far, 10 names in all: 'isValid',
  'parent', 'text', 'role', 'state', 'focusChild', 'childCount', 'child',
  'indexOfChild', 'viewAccessible'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's
  QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible that Python
  can read are attributes, 1 in all: 'm_view'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member QPointer<QQuickWebEngineView>
    QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible::m_view':
    a data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible is
    created at the first use, not by
    'QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_view = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_view.GET
  def _getM_view(self) -> Optional[QQuickWebEngineView]:
    """
    Reads Qt's data member 'QPointer<QQuickWebEngineView>
    QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible::m_view'.
    """
    #  reads the data member QPointer<QQuickWebEngineView>
    #      QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible::
    #      m_view
    address = self.uglySide.call(
        'ritual_get_15QtWebEngineCore45RenderWidgetHostViewQtDelegateQuickA'
        'ccessible6m_view',
    )
    from . import QQuickWebEngineView
    return QQuickWebEngineView._cuteAt(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool
    QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible::isValid()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwebenginecore-renderwidgethostviewqtdelegatequickaccessible.html
    """
    #  bool QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible::
    #      isValid() const
    ritual = (
        'ritual_ZNK15QtWebEngineCore45RenderWidgetHostViewQtDelegateQuickAc'
        'cessible7isValidEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK15QtWebEngineCore45RenderWidgetHostViewQtDelegateQ'
          'uickAccessible7isValidEv')
    return self.uglySide.call(ritual)

  def parent(self) -> Optional[QAccessibleInterface]:
    """
    Calls Qt's 'QAccessibleInterface
    *QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible::parent()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwebenginecore-renderwidgethostviewqtdelegatequickaccessible.html

    Returns
    -------

    Optional[QAccessibleInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAccessibleInterface
    #      *QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible::
    #      parent() const
    ritual = (
        'ritual_ZNK15QtWebEngineCore45RenderWidgetHostViewQtDelegateQuickAc'
        'cessible6parentEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK15QtWebEngineCore45RenderWidgetHostViewQtDelegateQ'
          'uickAccessible6parentEv')
    address = self.uglySide.call(ritual)
    return QAccessibleInterface._cuteAt(address)

  @overload(QAccessible.Text)
  def text(self, t: QAccessible.Text) -> str:
    """
    Calls Qt's 'QString
    QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible::text(
    QAccessible::Text t) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwebenginecore-renderwidgethostviewqtdelegatequickaccessible.html

    Parameters
    ----------

    t : QAccessible.Text
      Passed on as its number.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString
    #      QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible::
    #      text(QAccessible::Text t) const
    ritual = (
        'ritual_ZNK15QtWebEngineCore45RenderWidgetHostViewQtDelegateQuickAc'
        'cessible4textEN11QAccessible4TextE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK15QtWebEngineCore45RenderWidgetHostViewQtDelegateQ'
          'uickAccessible4textEN11QAccessible4TextE')
    return self.uglySide.call(ritual, t.value)

  def role(self) -> QAccessible.Role:
    """
    Calls Qt's 'QAccessible::Role
    QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible::role()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwebenginecore-renderwidgethostviewqtdelegatequickaccessible.html

    Returns
    -------

    QAccessible.Role
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QAccessible.Role(number)'
      gives.
    """
    #  QAccessible::Role
    #      QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible::
    #      role() const
    ritual = (
        'ritual_ZNK15QtWebEngineCore45RenderWidgetHostViewQtDelegateQuickAc'
        'cessible4roleEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK15QtWebEngineCore45RenderWidgetHostViewQtDelegateQ'
          'uickAccessible4roleEv')
    return QAccessible.Role(self.uglySide.call(ritual))

  def state(self) -> QAccessible.State:
    """
    Calls Qt's 'QAccessible::State
    QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible::state()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwebenginecore-renderwidgethostviewqtdelegatequickaccessible.html

    Returns
    -------

    QAccessible.State
      A new cute QAccessible::State around the copy Qt gave back. Python owns
      it.
    """
    #  QAccessible::State
    #      QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible::
    #      state() const
    ritual = (
        'ritual_ZNK15QtWebEngineCore45RenderWidgetHostViewQtDelegateQuickAc'
        'cessible5stateEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK15QtWebEngineCore45RenderWidgetHostViewQtDelegateQ'
          'uickAccessible5stateEv')
    address = self.uglySide.call(ritual)
    return QAccessible.State._cuteOwning(address)

  def focusChild(self) -> Optional[QAccessibleInterface]:
    """
    Calls Qt's 'QAccessibleInterface
    *QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible::
    focusChild() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwebenginecore-renderwidgethostviewqtdelegatequickaccessible.html

    Returns
    -------

    Optional[QAccessibleInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAccessibleInterface
    #      *QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible::
    #      focusChild() const
    ritual = (
        'ritual_ZNK15QtWebEngineCore45RenderWidgetHostViewQtDelegateQuickAc'
        'cessible10focusChildEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK15QtWebEngineCore45RenderWidgetHostViewQtDelegateQ'
          'uickAccessible10focusChildEv')
    address = self.uglySide.call(ritual)
    return QAccessibleInterface._cuteAt(address)

  def childCount(self) -> int:
    """
    Calls Qt's 'int
    QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible::
    childCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwebenginecore-renderwidgethostviewqtdelegatequickaccessible.html
    """
    #  int QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible::
    #      childCount() const
    ritual = (
        'ritual_ZNK15QtWebEngineCore45RenderWidgetHostViewQtDelegateQuickAc'
        'cessible10childCountEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK15QtWebEngineCore45RenderWidgetHostViewQtDelegateQ'
          'uickAccessible10childCountEv')
    return self.uglySide.call(ritual)

  @overload(int)
  def child(self, index: int) -> Optional[QAccessibleInterface]:
    """
    Calls Qt's 'QAccessibleInterface
    *QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible::child(
    int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwebenginecore-renderwidgethostviewqtdelegatequickaccessible.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QAccessibleInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAccessibleInterface
    #      *QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible::
    #      child(int index) const
    ritual = (
        'ritual_ZNK15QtWebEngineCore45RenderWidgetHostViewQtDelegateQuickAc'
        'cessible5childEi')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK15QtWebEngineCore45RenderWidgetHostViewQtDelegateQ'
          'uickAccessible5childEi')
    address = self.uglySide.call(ritual, index)
    return QAccessibleInterface._cuteAt(address)

  @overload(QAccessibleInterface)
  @overload(NoneType)
  def indexOfChild(self, c: Optional[QAccessibleInterface]) -> int:
    """
    Calls Qt's 'int
    QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible::
    indexOfChild(const QAccessibleInterface *a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwebenginecore-renderwidgethostviewqtdelegatequickaccessible.html

    Parameters
    ----------

    c : Optional[QAccessibleInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible::
    #      indexOfChild(const QAccessibleInterface *a0) const
    ritual = (
        'ritual_ZNK15QtWebEngineCore45RenderWidgetHostViewQtDelegateQuickAc'
        'cessible12indexOfChildEPK20QAccessibleInterface')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK15QtWebEngineCore45RenderWidgetHostViewQtDelegateQ'
          'uickAccessible12indexOfChildEPK20QAccessibleInterface')
    return self.uglySide.call(
        ritual, self._addressOf(c, 'QAccessibleInterface'),
    )

  def viewAccessible(self) -> Optional[QQuickWebEngineViewAccessible]:
    """
    Calls Qt's 'QQuickWebEngineViewAccessible
    *QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible::
    viewAccessible() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwebenginecore-renderwidgethostviewqtdelegatequickaccessible.html

    Returns
    -------

    Optional[QQuickWebEngineViewAccessible]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickWebEngineViewAccessible
    #      *QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible::
    #      viewAccessible() const
    address = self.uglySide.call(
        'ritual_ZNK15QtWebEngineCore45RenderWidgetHostViewQtDelegateQuickAc'
        'cessible14viewAccessibleEv',
    )
    from . import QQuickWebEngineViewAccessible
    return QQuickWebEngineViewAccessible._cuteAt(address)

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

  @overload(QObject, QQuickWebEngineView)
  @overload(QObject, NoneType)
  @overload(NoneType, QQuickWebEngineView)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      o: Optional[QObject],
      view: Optional[QQuickWebEngineView],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible::
    RenderWidgetHostViewQtDelegateQuickAccessible(QObject *o,
    QQuickWebEngineView *view)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwebenginecore-renderwidgethostviewqtdelegatequickaccessible.html

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    view : Optional[QQuickWebEngineView]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QtWebEngineCore::RenderWidgetHostViewQtDelegateQuickAccessible::
    #      RenderWidgetHostViewQtDelegateQuickAccessible(QObject *o,
    #      QQuickWebEngineView *view)
    self._noteCreation(
        RenderWidgetHostViewQtDelegateQuickAccessible,
        lambda: Rituals.callFrom(
            'QtWebEngineQuick',
            'ritual_ZN15QtWebEngineCore45RenderWidgetHostViewQtDelegateQuic'
            'kAccessibleC1EP7QObjectP19QQuickWebEngineView',
            self._addressOf(o, 'QObject'), self._addressOf(view),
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
