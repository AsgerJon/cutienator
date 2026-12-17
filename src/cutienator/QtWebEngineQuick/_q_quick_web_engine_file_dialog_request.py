"""
QQuickWebEngineFileDialogRequest binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QQuickWebEngineFileDialogRequest
#  in 'QtWebEngineQuick/private/qquickwebenginedialogrequests_p.h', a header
#  ClassGenerator writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteNum, WAIT
from ..QtCore import QObject
from ._web_request import WebRequest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QStringList
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QStringList = WAIT['QStringList']


class QQuickWebEngineFileDialogRequest(QObject):
  """
  The cute side of Qt's QQuickWebEngineFileDialogRequest: the user clicked on
  a field of files, '<input type="file">', in a page of Qt Quick's web view.
  A program shows a dialog of its own, and answers then or later:

    waiting = []

    def asked(request):
      request.setAccepted(True)
      waiting.append(request)

    view.fileDialogRequested.connect(asked)
    #  Later, as the user has chosen:
    waiting.pop().dialogAccept(['/home/user/picture.png'])

  It is built on the cute 'QObject', as Qt's QQuickWebEngineFileDialogRequest
  is built on Qt's QObject, and has everything that class has.

  An eldritch class: a program cannot make one by its name. A
  QQuickWebEngineView hands them out, by its signal 'fileDialogRequested'.

  Qt's own words, for QML:
  https://doc.qt.io/qt-6/qml-qtwebengine-filedialogrequest.html

  What exists
  -----------

  Every function Qt's QQuickWebEngineFileDialogRequest offers a program, 7
  names in all: 'acceptedMimeTypes', 'defaultFileName', 'mode', 'isAccepted',
  'setAccepted', 'dialogAccept' and 'dialogReject', and the enumerating class
  'FileMode'.

  What to expect
  --------------

  - Qt leaves the C++ object to the garbage collector of QML. The cute
    object holds it, as a variable of QML does: keep the request until it is
    answered, as the list above does. A connection to its 'dialogAccept'
    does not keep it.
  - As long as a request that was taken on is not answered, a click on that
    field asks for nothing.
  - Qt gives the page what it is handed, without a look at 'mode' or at
    whether the file is there: a page that wanted one gets two, and a file
    that is not there is an empty one to it.
  - A second answer does nothing, and neither does one that comes after the
    page or the view is gone.
  - Qt removes the C++ object with its engine of QML. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  #  The enumerating class Qt writes inside
  #  QQuickWebEngineFileDialogRequest.

  class FileMode(CuteNum):
    """
    The enum 'QQuickWebEngineFileDialogRequest::FileMode' of Qt, with the 4
    names Qt gives in it.
    """

    FileModeOpen = Kee[int](0)
    FileModeOpenMultiple = Kee[int](1)
    FileModeUploadFolder = Kee[int](2)
    FileModeSave = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickWebEngineFileDialogRequest'

  #  A program may use a QQuickWebEngineFileDialogRequest and may not make
  #  one by its name. So calling the class raises 'EldritchError'; see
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

  def acceptedMimeTypes(self) -> QStringList:
    """
    Calls Qt's 'QStringList
    QQuickWebEngineFileDialogRequest::acceptedMimeTypes() const': the types
    of file the page wants, as it wrote them: 'image/png' and '.txt' alike;
    empty where it takes any.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQuickWebEngineFileDialogRequest::acceptedMimeTypes()
    #      const
    from ..QtCore import QStringList
    address = self.uglySide.call(
        'ritual_cute_web_file_dialog_accepted_mime_types')
    return QStringList._cuteOwning(address)

  def defaultFileName(self) -> str:
    """
    Calls Qt's 'QString QQuickWebEngineFileDialogRequest::defaultFileName()
    const': the name the page offers for a file to be written.
    """
    #  QString QQuickWebEngineFileDialogRequest::defaultFileName() const
    return self.uglySide.call(
        'ritual_cute_web_file_dialog_default_file_name')

  def mode(self) -> QQuickWebEngineFileDialogRequest.FileMode:
    """
    Calls Qt's 'FileMode QQuickWebEngineFileDialogRequest::mode() const':
    whether one file is wanted, several, a folder, or a file to write.

    Returns
    -------

    QQuickWebEngineFileDialogRequest.FileMode
      The member standing for the number Qt gave back.
    """
    #  FileMode QQuickWebEngineFileDialogRequest::mode() const
    number = self.uglySide.call('ritual_cute_web_file_dialog_mode')
    return QQuickWebEngineFileDialogRequest.FileMode(number)

  def isAccepted(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineFileDialogRequest::isAccepted() const':
    whether the program answers this one itself. False at first, and then Qt
    shows its own dialog once the functions connected to the signal have run.
    """
    #  bool QQuickWebEngineFileDialogRequest::isAccepted() const
    return self.uglySide.call('ritual_cute_web_file_dialog_is_accepted')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool)
  def setAccepted(self, accepted: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineFileDialogRequest::setAccepted(bool
    accepted)': says in a function connected to the signal that the program
    shows the dialog itself, so that Qt does not. Said later, it changes
    nothing: Qt looks once the functions connected have run. A page whose
    request was taken on waits for 'dialogAccept' or 'dialogReject'.

    Parameters
    ----------

    accepted : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineFileDialogRequest::setAccepted(bool accepted)
    self.uglySide.call('ritual_cute_web_file_dialog_set_accepted', accepted)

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

  @overload(QStringList)
  def dialogAccept(self, files: QStringList) -> None:
    """
    Calls Qt's 'void QQuickWebEngineFileDialogRequest::dialogAccept(const
    QStringList &files)': gives the page the files the user chose.

    Parameters
    ----------

    files : QStringList
      Where the files are: whole paths from the root on, or addresses
      as 'file:///...'. Qt leaves another one out with a warning, and
      an empty list is as 'dialogReject'. A list or tuple of Python is
      made into one first, and refused when an element does not fit.
    """
    #  void QQuickWebEngineFileDialogRequest::dialogAccept(const QStringList
    #      &files)
    self.uglySide.call(
        'ritual_cute_web_file_dialog_dialog_accept', self._valueOf(files))

  def dialogReject(self) -> None:
    """
    Calls Qt's 'void QQuickWebEngineFileDialogRequest::dialogReject()': gives
    the page no file: one chosen before is gone as well.
    """
    #  void QQuickWebEngineFileDialogRequest::dialogReject()
    self.uglySide.call('ritual_cute_web_file_dialog_dialog_reject')
