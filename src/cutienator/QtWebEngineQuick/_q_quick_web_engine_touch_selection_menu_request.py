"""
QQuickWebEngineTouchSelectionMenuRequest binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares
#  QQuickWebEngineTouchSelectionMenuRequest in
#  'QtWebEngineQuick/private/qquickwebenginetouchselectionmenurequest_p.h', a
#  header ClassGenerator writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteFlags
from ..QtCore import QObject
from ._web_request import WebRequest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QRect


class QQuickWebEngineTouchSelectionMenuRequest(QObject):
  """
  The cute side of Qt's QQuickWebEngineTouchSelectionMenuRequest: the user
  marked a text with a finger in a page of Qt Quick's web view, and a small
  menu belongs beside it:

    def asked(request):
      request.setAccepted(True)
      flags = request.touchSelectionCommandFlags()
      if QQuickWebEngineTouchSelectionMenuRequest.Copy in flags:
        view.triggerWebAction(QQuickWebEngineView.Copy)

    view.touchSelectionMenuRequested.connect(asked)

  It is built on the cute 'QObject', as Qt's
  QQuickWebEngineTouchSelectionMenuRequest is built on Qt's QObject, and has
  everything that class has.

  An eldritch class: a program cannot make one by its name. A
  QQuickWebEngineView hands them out, by its signal
  'touchSelectionMenuRequested'.

  Qt's own words, for QML:
  https://doc.qt.io/qt-6/qml-qtwebengine-touchselectionmenurequest.html

  What exists
  -----------

  Every function Qt's QQuickWebEngineTouchSelectionMenuRequest offers a
  program, 4 names in all: 'selectionBounds', 'touchSelectionCommandFlags',
  'isAccepted' and 'setAccepted', and the enumerating class
  'TouchSelectionCommandFlag'.

  What to expect
  --------------

  - 'setAccepted' counts in a function connected to the signal, not after
    it.
  - Qt leaves the C++ object to the garbage collector of QML. The cute
    object holds it, as a variable of QML does.
  - Qt removes the C++ object with its engine of QML. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  #  The enumerating class Qt writes inside
  #  QQuickWebEngineTouchSelectionMenuRequest.

  class TouchSelectionCommandFlag(CuteFlags):
    """
    The flags enum
    'QQuickWebEngineTouchSelectionMenuRequest::TouchSelectionCommandFlag' of
    Qt, with the 3 names Qt gives in it. Qt names the type of its
    combinations
    'QQuickWebEngineTouchSelectionMenuRequest::TouchSelectionCommandFlags'.
    """

    Cut = 0x1
    Copy = 0x2
    Paste = 0x4

  TouchSelectionCommandFlags = TouchSelectionCommandFlag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickWebEngineTouchSelectionMenuRequest'

  #  A program may use a QQuickWebEngineTouchSelectionMenuRequest and may not
  #  make one by its name. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  A value of QML has the C++ object for as long as Python has the cute
  #  one, so what that is handed to, as 'QJSEngine.newQObject', does not keep
  #  it for good; see 'CuteMixin._isLentClass'.
  __lent_by_address__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def selectionBounds(self) -> QRect:
    """
    Calls Qt's 'QRect
    QQuickWebEngineTouchSelectionMenuRequest::selectionBounds() const': where
    the marked text is, in the view.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QQuickWebEngineTouchSelectionMenuRequest::selectionBounds()
    #      const
    from ..QtCore import QRect
    address = self.uglySide.call(
        'ritual_cute_web_touch_menu_selection_bounds')
    return QRect._cuteOwning(address)

  def touchSelectionCommandFlags(
      self,
  ) -> QQuickWebEngineTouchSelectionMenuRequest.TouchSelectionCommandFlag:
    """
    Calls Qt's 'TouchSelectionCommandFlags touchSelectionCommandFlags()
    const': what can be done with the text: cut, copied, pasted over.

    Returns
    -------

    QQuickWebEngineTouchSelectionMenuRequest.TouchSelectionCommandFlag
      The flags standing for the number Qt gave back.
    """
    #  TouchSelectionCommandFlags touchSelectionCommandFlags() const
    number = self.uglySide.call(
        'ritual_cute_web_touch_menu_touch_selection_command_flags')
    cls = QQuickWebEngineTouchSelectionMenuRequest
    return cls.TouchSelectionCommandFlag(number)

  def isAccepted(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineTouchSelectionMenuRequest::isAccepted()
    const': whether the program shows a menu of its own. False at first, and
    then Qt shows its own once the functions connected to the signal have
    run.
    """
    #  bool QQuickWebEngineTouchSelectionMenuRequest::isAccepted() const
    return self.uglySide.call('ritual_cute_web_touch_menu_is_accepted')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool)
  def setAccepted(self, accepted: bool) -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineTouchSelectionMenuRequest::setAccepted(bool accepted)':
    says in a function connected to the signal that the program shows the
    menu itself, so that Qt does not. Said later, it changes nothing: Qt
    looks once the functions connected have run.

    Parameters
    ----------

    accepted : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineTouchSelectionMenuRequest::setAccepted(bool
    #      accepted)
    self.uglySide.call('ritual_cute_web_touch_menu_set_accepted', accepted)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _startStanding(self) -> None:
    """
    Holds the C++ object as a variable of QML does, for as long as Python has
    this one; see 'WebRequest.hold'.
    """
    WebRequest.hold(self)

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
