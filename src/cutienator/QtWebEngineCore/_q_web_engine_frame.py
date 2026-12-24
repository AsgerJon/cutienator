"""
QWebEngineFrame binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineCore/qwebengineframe.h, Qt 6.12.0. Changes made here are lost,
#  save 'runJavaScript' and 'printToPdf', written by hand on 2026-12-16, and
#  'printToPdf', written by hand on 2026-12-24, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from collections.abc import Callable
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QSizeF, QUrl
  from ..QtQml import QJSValue
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QJSValue = WAIT['QJSValue']

#  The class of None, for a signature that takes None in the place of a
#  function.
NoneType = type(None)


class QWebEngineFrame(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWebEngineFrame: a plain Python object standing in
  front of one C++ QWebEngineFrame.

  C++ hands a QWebEngineFrame around as a copy, so every C++ QWebEngineFrame
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QWebEngineFrame that has a ritual and that Python
  can call so far, 11 names in all: 'isValid', 'name', 'htmlName',
  'children', 'url', 'size', 'isMainFrame', 'runJavaScript', 'printToPdf',
  '__eq__', '__ne__'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWebEngineFrame &QWebEngineFrame::operator=(const QWebEngineFrame
    &other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QWebEngineFrame::QWebEngineFrame(QWebEngineFrame &&other)': takes a
    type Python has no way to hand over yet.
  - Qt's 'QWebEngineFrame &QWebEngineFrame::operator=(QWebEngineFrame
    &&other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QWebEngineFrame::~QWebEngineFrame()': the destructor: Python
    removes its C++ QWebEngineFrame by it, and has no other use for it.
  - Qt's 'void QWebEngineFrame::runJavaScript(const QString &script, quint32
    worldId)': takes in Python what 'void
    QWebEngineFrame::runJavaScript(const QString &script, quint32 worldId,
    std::nullptr_t a2)' takes.

  What has no ritual
  ------------------

  6 of the 32 functions Qt declares: 6 not a gap.

  What to expect
  --------------

  - The C++ QWebEngineFrame is created by 'QWebEngineFrame(...)' at once
    where it is handed a cute object, a list, a map or memory, which Qt reads
    as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWebEngineFrame back gives a copy the ritual made for
    Python, in a new cute QWebEngineFrame.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEngineFrame'

  #  Qt's '~QWebEngineFrame()'. Naming it makes this a value class: Python
  #  owns every C++ QWebEngineFrame behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QWebEngineFrameD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QWebEngineFrame::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineframe.html#isValid
    """
    #  bool QWebEngineFrame::isValid() const
    return self.uglySide.call('ritual_ZNK15QWebEngineFrame7isValidEv')

  def name(self) -> str:
    """
    Calls Qt's 'QString QWebEngineFrame::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineframe.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebEngineFrame::name() const
    return self.uglySide.call('ritual_ZNK15QWebEngineFrame4nameEv')

  def htmlName(self) -> str:
    """
    Calls Qt's 'QString QWebEngineFrame::htmlName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineframe.html#htmlName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebEngineFrame::htmlName() const
    return self.uglySide.call('ritual_ZNK15QWebEngineFrame8htmlNameEv')

  def children(self) -> QList[QWebEngineFrame]:
    """
    Calls Qt's 'QList<QWebEngineFrame> QWebEngineFrame::children() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineframe.html#children

    Returns
    -------

    QList[QWebEngineFrame]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QWebEngineFrame> QWebEngineFrame::children() const
    address = self.uglySide.call('ritual_ZNK15QWebEngineFrame8childrenEv')
    return QList[QWebEngineFrame]._cuteOwning(address)

  def url(self) -> QUrl:
    """
    Calls Qt's 'QUrl QWebEngineFrame::url() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineframe.html#url

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QWebEngineFrame::url() const
    address = self.uglySide.call('ritual_ZNK15QWebEngineFrame3urlEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def size(self) -> QSizeF:
    """
    Calls Qt's 'QSizeF QWebEngineFrame::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineframe.html#size

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF QWebEngineFrame::size() const
    address = self.uglySide.call('ritual_ZNK15QWebEngineFrame4sizeEv')
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  def isMainFrame(self) -> bool:
    """
    Calls Qt's 'bool QWebEngineFrame::isMainFrame() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineframe.html#isMainFrame
    """
    #  bool QWebEngineFrame::isMainFrame() const
    return self.uglySide.call('ritual_ZNK15QWebEngineFrame11isMainFrameEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QWebEngineFrame:
    """
    Gives a new QWebEngineFrame made by Qt's copy constructor: a C++
    QWebEngineFrame of its own, which Python owns, holding what this one
    holds.
    """
    return QWebEngineFrame(self)

  def __deepcopy__(self, memo: dict) -> QWebEngineFrame:
    """As '__copy__': C++ copies a QWebEngineFrame whole."""
    return QWebEngineFrame(self)

  @overload(THIS)
  def __eq__(self, rhs: QWebEngineFrame) -> bool:
    """
    Calls Qt's 'bool operator==(const QWebEngineFrame &lhs, const
    QWebEngineFrame &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineframe.html#operator==

    Parameters
    ----------

    rhs : QWebEngineFrame
      Passed on as a value: Qt reads the C++ QWebEngineFrame, which stays
      Python's own.
    """
    #  bool operator==(const QWebEngineFrame &lhs, const QWebEngineFrame
    #      &rhs)
    return Rituals.callFrom(
        'QtWebEngineCore', 'ritual_ZeqRK15QWebEngineFrameS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QWebEngineFrame) -> bool:
    """
    Calls Qt's 'bool operator!=(const QWebEngineFrame &lhs, const
    QWebEngineFrame &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineframe.html#operator!=

    Parameters
    ----------

    rhs : QWebEngineFrame
      Passed on as a value: Qt reads the C++ QWebEngineFrame, which stays
      Python's own.
    """
    #  bool operator!=(const QWebEngineFrame &lhs, const QWebEngineFrame
    #      &rhs)
    return Rituals.callFrom(
        'QtWebEngineCore', 'ritual_ZneRK15QWebEngineFrameS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QWebEngineFrame::QWebEngineFrame()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineframe.html#QWebEngineFrame
    """
    #  QWebEngineFrame::QWebEngineFrame()
    self._noteCreation(QWebEngineFrame, lambda: Rituals.callFrom(
        'QtWebEngineCore', 'ritual_ZN15QWebEngineFrameC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QWebEngineFrame) -> None:
    """
    Calls Qt's 'QWebEngineFrame::QWebEngineFrame(const QWebEngineFrame
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineframe.html#QWebEngineFrame

    Parameters
    ----------

    other : QWebEngineFrame
      Passed on as a value: Qt reads the C++ QWebEngineFrame, which stays
      Python's own.
    """
    #  QWebEngineFrame::QWebEngineFrame(const QWebEngineFrame &other)
    self._noteCreation(QWebEngineFrame, lambda: Rituals.callFrom(
        'QtWebEngineCore', 'ritual_ZN15QWebEngineFrameC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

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

  @overload(str)
  def runJavaScript(self, script: str) -> None:
    """
    Calls Qt's 'void QWebEngineFrame::runJavaScript(const QString &script,
    std::nullptr_t a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineframe.html#runJavaScript

    Parameters
    ----------

    script : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QWebEngineFrame::runJavaScript(const QString &script,
    #      std::nullptr_t a1)
    self.uglySide.call(
        'ritual_ZN15QWebEngineFrame13runJavaScriptERK7QStringDn', script,
    )

  @overload(str, int)
  def runJavaScript(self, script: str, worldId: int) -> None:
    """
    Calls Qt's 'void QWebEngineFrame::runJavaScript(const QString &script,
    quint32 worldId, std::nullptr_t a2)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineframe.html#runJavaScript

    Parameters
    ----------

    script : str
      Passed on as it is: a QString is made of it for the call.

    worldId : int
      Passed on as it is, from 0 to 255.

    Raises
    ------

    OverflowError
      'worldId' is below 0 or above 2 ** 32 - 1.

    ValueError
      'worldId' is above 255; see 'QWebEngineProfile._checkWorld'.
    """
    #  void QWebEngineFrame::runJavaScript(const QString &script, quint32
    #      worldId, std::nullptr_t a2)
    from . import QWebEngineProfile
    QWebEngineProfile._checkWorld(worldId)
    self.uglySide.call(
        'ritual_ZN15QWebEngineFrame13runJavaScriptERK7QStringjDn',
        script, worldId,
    )

  @overload(str, QJSValue)
  def runJavaScript(self, script: str, callback: QJSValue) -> None:
    """
    Calls Qt's 'void QWebEngineFrame::runJavaScript(const QString &script,
    const QJSValue &callback)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineframe.html#runJavaScript

    Parameters
    ----------

    script : str
      Passed on as it is: a QString is made of it for the call.

    callback : QJSValue
      Passed on as a value: Qt reads the C++ QJSValue, which stays Python's
      own.
    """
    #  void QWebEngineFrame::runJavaScript(const QString &script, const
    #      QJSValue &callback)
    self.uglySide.call(
        'ritual_ZN15QWebEngineFrame13runJavaScriptERK7QStringRK8QJSValue',
        script, self._valueOf(callback),
    )

  @overload(str, int, QJSValue)
  def runJavaScript(
      self,
      script: str,
      worldId: int,
      callback: QJSValue,
  ) -> None:
    """
    Calls Qt's 'void QWebEngineFrame::runJavaScript(const QString &script,
    quint32 worldId, const QJSValue &callback)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineframe.html#runJavaScript

    Parameters
    ----------

    script : str
      Passed on as it is: a QString is made of it for the call.

    worldId : int
      Passed on as it is, from 0 to 255.

    callback : QJSValue
      Passed on as a value: Qt reads the C++ QJSValue, which stays Python's
      own.

    Raises
    ------

    OverflowError
      'worldId' is below 0 or above 2 ** 32 - 1.

    ValueError
      'worldId' is above 255; see 'QWebEngineProfile._checkWorld'.
    """
    #  void QWebEngineFrame::runJavaScript(const QString &script, quint32
    #      worldId, const QJSValue &callback)
    from . import QWebEngineProfile
    QWebEngineProfile._checkWorld(worldId)
    self.uglySide.call(
        'ritual_ZN15QWebEngineFrame13runJavaScriptERK7QStringjRK8QJSValue',
        script, worldId, self._valueOf(callback),
    )

  @overload(str, Callable)
  @overload(str, NoneType)
  def runJavaScript(
      self,
      script: str,
      callback: Optional[Callable],
  ) -> None:
    """
    Runs a script in the frame and hands its result to a function of Python,
    as Qt's template 'void QWebEngineFrame::runJavaScript(const QString
    &script, Functor &&callback)' does with a function of C++:
    'frame.runJavaScript("document.title", lambda result:
    print(result.value()))'. The script runs in the world of the number 0,
    that of the page itself; see the form with 'worldId'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineframe.html#runJavaScript

    Parameters
    ----------

    script : str
      Passed on as it is: a QString is made of it for the call.

    callback : Optional[Callable]
      Called with the result, a QVariant; see the form with 'worldId'.
      None, as left out: the script runs, and nothing has its result.
    """
    self.runJavaScript(script, 0, callback)

  @overload(str, int, Callable)
  @overload(str, int, NoneType)
  def runJavaScript(
      self,
      script: str,
      worldId: int,
      callback: Optional[Callable],
  ) -> None:
    """
    Runs a script in one world of the frame and hands its result to a
    function of Python, as Qt's template 'void
    QWebEngineFrame::runJavaScript(const QString &script, quint32 worldId,
    Functor &&callback)' does with a function of C++. Written by hand
    on 2026-12-16, on the hand ritual 'ritual_cute_frame_run_java_script'.

    Qt returns at once, and calls the function once the script has run,
    with Python's own copy of the result, a QVariant: 'result.value()' is
    the number, the text, the list or the dict the script ends with, and
    None for nothing, as where it raised. Python holds the function until Qt
    lets go of it, after that call. What it raises is kept by
    'Rituals.keepException' and raised where Python was. A frame the page no
    longer has runs nothing, and the function is called with an invalid
    QVariant: 'result.isValid()' is False. A frame with no page, as
    'QWebEngineFrame()', lets go of the function and does not call it.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineframe.html#runJavaScript-2

    Parameters
    ----------

    script : str
      Passed on as it is: a QString is made of it for the call.

    worldId : int
      Passed on as it is: the world of scripts this one runs in, as a member
      of QWebEngineScript.ScriptWorldId.

    callback : Optional[Callable]
      Called with a QVariant. None: the script runs, and nothing has its
      result.

    Raises
    ------

    TypeError
      'callback' cannot be called with one argument, which the C++
      compiler refuses. Nothing reaches C++ then.

    OverflowError
      'worldId' is below 0 or above 2 ** 32 - 1.
    """
    from ..QtCore import QVariant
    from . import QWebEngineProfile
    if callback is None:
      self.runJavaScript(script, worldId)
      return
    QWebEngineProfile._checkWorld(worldId)
    address = self._valueOf(self)
    QWebEngineProfile._keepForResult(
        callback, 'QWebEngineFrame::runJavaScript', QVariant,
        lambda call, drop, key: Rituals.callFrom(
            'QtWebEngineCore', 'ritual_cute_frame_run_java_script', address,
            script, worldId, call, drop, key))

  @overload(str)
  def printToPdf(self, filePath: str) -> None:
    """
    Calls Qt's 'void QWebEngineFrame::printToPdf(const QString &filePath)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineframe.html#printToPdf-1

    Parameters
    ----------

    filePath : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QWebEngineFrame::printToPdf(const QString &filePath)
    self.uglySide.call(
        'ritual_ZN15QWebEngineFrame10printToPdfERK7QString', filePath,
    )

  @overload()
  def printToPdf(self) -> None:
    """
    Calls Qt's 'void QWebEngineFrame::printToPdf(std::nullptr_t a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineframe.html#printToPdf
    """
    #  void QWebEngineFrame::printToPdf(std::nullptr_t a0)
    self.uglySide.call('ritual_ZN15QWebEngineFrame10printToPdfEDn')

  @overload(QJSValue)
  def printToPdf(self, callback: QJSValue) -> None:
    """
    Calls Qt's 'void QWebEngineFrame::printToPdf(const QJSValue &callback)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineframe.html#printToPdf

    Parameters
    ----------

    callback : QJSValue
      Passed on as a value: Qt reads the C++ QJSValue, which stays Python's
      own.

    Raises
    ------

    ValueError
      There is no function in it (the ledger's P274).
    """
    #  void QWebEngineFrame::printToPdf(const QJSValue &callback)
    if callback.isUndefined():
      infoSpec = """There is no function in this %s: Qt calls it with the
      result, and ended the program."""
      info = infoSpec % type(callback).__name__
      raise ValueError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN15QWebEngineFrame10printToPdfERK8QJSValue',
        self._valueOf(callback),
    )

  @overload(Callable)
  def printToPdf(self, resultCallback: Callable) -> None:
    """
    Prints the frame as a PDF document and hands its bytes to a function of
    Python, as Qt's template 'void QWebEngineFrame::printToPdf(Functor
    &&resultCallback)' does with a function of C++. Written by hand on
    2026-12-16, on the hand ritual 'ritual_cute_frame_print_to_pdf'.

    Qt returns at once, and calls the function when the document is made,
    with a QByteArray of Python's own: empty where the printing failed, as
    while another printing of the page still runs. A frame that is not valid
    has no document: the function is called with an empty one, at once. The
    frame of a page that is discarded must not be printed: Qt ends the
    program, and nothing tells a frame that; QWebEnginePage refuses it.
    Python holds the function until Qt lets go of it, after that call. What
    it raises is kept by 'Rituals.keepException' and raised where Python
    was. None is refused: nothing would have the document.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineframe.html#printToPdf

    Parameters
    ----------

    resultCallback : Callable
      Called with a QByteArray.

    Raises
    ------

    TypeError
      'resultCallback' cannot be called with one argument, which the C++
      compiler refuses. Nothing reaches C++ then.
    """
    from ..QtCore import QByteArray
    from . import QWebEngineProfile
    if not self.isValid():
      #  Qt would keep the function of a frame with no page for good.
      QWebEngineProfile._checkCallback(
          resultCallback, 'resultCallback', 1, 'QWebEngineFrame::printToPdf')
      resultCallback(QByteArray())
      return
    address = self._valueOf(self)
    QWebEngineProfile._keepForResult(
        resultCallback, 'QWebEngineFrame::printToPdf', QByteArray,
        lambda call, drop, key: Rituals.callFrom(
            'QtWebEngineCore', 'ritual_cute_frame_print_to_pdf', address,
            call, drop, key))


#  Qt's 'QList<QWebEngineFrame>': the list of QWebEngineFrame, which
#  'QList[QWebEngineFrame]' gives. It is made here, so that there is one as
#  soon as there can be a QWebEngineFrame.
QList.createSpecialization(
    QWebEngineFrame, 'value',
    make='ritual_list_make_QWebEngineFrame',
    add='ritual_list_add_QWebEngineFrame',
    size='ritual_list_size_QWebEngineFrame',
    at='ritual_list_at_QWebEngineFrame',
    drop='ritual_list_drop_QWebEngineFrame',
)
