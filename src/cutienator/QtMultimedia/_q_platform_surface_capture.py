"""
QPlatformSurfaceCapture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qplatformsurfacecapture_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QPlatformSurfaceCapture to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from . import QPlatformVideoSource

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QScreen
  from . import QCapturableWindow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCapturableWindow = WAIT['QCapturableWindow']
  QScreen = WAIT['QScreen']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlatformSurfaceCapture(QPlatformVideoSource):
  """
  The cute side of Qt's QPlatformSurfaceCapture: a plain Python object
  standing in front of one C++ QPlatformSurfaceCapture.

  It is built on the cute 'QPlatformVideoSource', as Qt's
  QPlatformSurfaceCapture is built on Qt's QPlatformVideoSource, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QPlatformSurfaceCapture that has a ritual and that
  Python can call so far, 17 names in all: 'metaObject', 'tr', 'setActive',
  'isActive', 'error', 'errorString', 'setFrameRate', 'frameRate',
  'setIgnoreCursor', 'ignoreCursor', 'setIgnoreDropShadow',
  'ignoreDropShadow', 'setActiveInternal', 'updateError', 'sourceChanged',
  'errorOccurred', 'frameRateChanged'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's QPlatformSurfaceCapture that Python can read are
  attributes, 4 in all: 'm_frameRate', 'm_active', 'm_ignoreCursor',
  'm_ignoreDropShadow'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QPlatformSurfaceCapture::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QPlatformSurfaceCapture::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'void QPlatformSurfaceCapture::setSource(Source source)': takes a
    type Python has no way to hand over yet.
  - Qt's 'Source QPlatformSurfaceCapture::source() const': gives a type
    Python has no way to take yet.
  - Qt's 'bool QPlatformSurfaceCapture::checkScreenWithError(ScreenSource
    &screen)': names 'QPlatformSurfaceCapture::ScreenSource', which has no
    cute class yet.
  - Qt's 'writes the data member std::optional<qreal>
    QPlatformSurfaceCapture::m_frameRate': a data member of a type Python has
    no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 27 functions Qt declares: 2 not a gap; 1 the class is abstract, so
  C++ cannot make one, and the Cute++ class does not fill in every function
  it leaves open; 1 a template.

  What to expect
  --------------

  - The C++ QPlatformSurfaceCapture is created at the first use, not by
    'QPlatformSurfaceCapture(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPlatformSurfaceCapture.
  - Qt tells when it has removed the C++ QPlatformSurfaceCapture. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QPlatformSurfaceCapture that has no cute function yet,
    '__init__', 'checkScreenWithError', 'setSource', 'source', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QPlatformSurfaceCapture, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class Error(CuteNum, scoped=True):
    """
    The enum 'QPlatformSurfaceCapture::Error' of Qt, with the 5 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    NoError = Kee[int](0)
    InternalError = Kee[int](1)
    CapturingNotSupported = Kee[int](2)
    CaptureFailed = Kee[int](4)
    NotFound = Kee[int](5)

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
    Calls Qt's 'QString QPlatformSurfaceCapture::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformsurfacecapture.html#tr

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
    #  QString QPlatformSurfaceCapture::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN23QPlatformSurfaceCapture2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformSurfaceCapture'
  #  The signals Qt declares in QPlatformSurfaceCapture, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('sourceChanged', 'errorOccurred', 'frameRateChanged')

  #  The functions Qt calls itself that QPlatformSurfaceCapture is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'setActiveInternal': (
          ('_ZN23QPlatformSurfaceCapture17setActiveInternalEb',
           ('bool', 'number', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlatformSurfaceCapture, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_frameRate = Field()
  m_active = Field()
  m_ignoreCursor = Field()
  m_ignoreDropShadow = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_frameRate.GET
  def _getM_frameRate(self) -> Optional[float]:
    """
    Reads Qt's data member 'std::optional<qreal>
    QPlatformSurfaceCapture::m_frameRate'.
    """
    #  reads the data member std::optional<qreal>
    #      QPlatformSurfaceCapture::m_frameRate
    address = self.uglySide.call(
        'ritual_get_23QPlatformSurfaceCapture11m_frameRate',
    )
    if address is None:
      return None
    found = ctypes.c_double.from_address(address).value
    return found

  @m_active.GET
  def _getM_active(self) -> bool:
    """
    Reads Qt's data member 'bool QPlatformSurfaceCapture::m_active'.
    """
    #  reads the data member bool QPlatformSurfaceCapture::m_active
    return self.uglySide.call(
        'ritual_get_23QPlatformSurfaceCapture8m_active',
    )

  @m_ignoreCursor.GET
  def _getM_ignoreCursor(self) -> bool:
    """
    Reads Qt's data member 'bool QPlatformSurfaceCapture::m_ignoreCursor'.
    """
    #  reads the data member bool QPlatformSurfaceCapture::m_ignoreCursor
    return self.uglySide.call(
        'ritual_get_23QPlatformSurfaceCapture14m_ignoreCursor',
    )

  @m_ignoreDropShadow.GET
  def _getM_ignoreDropShadow(self) -> bool:
    """
    Reads Qt's data member 'bool
    QPlatformSurfaceCapture::m_ignoreDropShadow'.
    """
    #  reads the data member bool QPlatformSurfaceCapture::m_ignoreDropShadow
    return self.uglySide.call(
        'ritual_get_23QPlatformSurfaceCapture18m_ignoreDropShadow',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QPlatformSurfaceCapture::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformsurfacecapture.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QPlatformSurfaceCapture::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23QPlatformSurfaceCapture10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def isActive(self) -> bool:
    """
    Calls Qt's 'bool QPlatformSurfaceCapture::isActive() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformsurfacecapture.html#isActive
    """
    #  bool QPlatformSurfaceCapture::isActive() const
    ritual = 'ritual_ZNK23QPlatformSurfaceCapture8isActiveEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK23QPlatformSurfaceCapture8isActiveEv'
    return self.uglySide.call(ritual)

  def error(self) -> Error:
    """
    Calls Qt's 'Error QPlatformSurfaceCapture::error() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformsurfacecapture.html#error

    Returns
    -------

    Error
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Error(number)' gives.
    """
    #  Error QPlatformSurfaceCapture::error() const
    return QPlatformSurfaceCapture.Error(self.uglySide.call(
        'ritual_ZNK23QPlatformSurfaceCapture5errorEv',
    ))

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QPlatformSurfaceCapture::errorString() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformsurfacecapture.html#errorString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QPlatformSurfaceCapture::errorString() const
    return self.uglySide.call(
        'ritual_ZNK23QPlatformSurfaceCapture11errorStringEv',
    )

  def frameRate(self) -> Optional[float]:
    """
    Calls Qt's 'std::optional<qreal> QPlatformSurfaceCapture::frameRate()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformsurfacecapture.html#frameRate

    Returns
    -------

    Optional[float]
      What Qt gave back. None where Qt gave back none.
    """
    #  std::optional<qreal> QPlatformSurfaceCapture::frameRate() const
    address = self.uglySide.call(
        'ritual_ZNK23QPlatformSurfaceCapture9frameRateEv',
    )
    if address is None:
      return None
    found = ctypes.c_double.from_address(address).value
    return found

  def ignoreCursor(self) -> bool:
    """
    Calls Qt's 'bool QPlatformSurfaceCapture::ignoreCursor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformsurfacecapture.html#ignoreCursor
    """
    #  bool QPlatformSurfaceCapture::ignoreCursor() const
    return self.uglySide.call(
        'ritual_ZNK23QPlatformSurfaceCapture12ignoreCursorEv',
    )

  def ignoreDropShadow(self) -> bool:
    """
    Calls Qt's 'bool QPlatformSurfaceCapture::ignoreDropShadow() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformsurfacecapture.html#ignoreDropShadow
    """
    #  bool QPlatformSurfaceCapture::ignoreDropShadow() const
    return self.uglySide.call(
        'ritual_ZNK23QPlatformSurfaceCapture16ignoreDropShadowEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_active.SET
  def _setM_active(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPlatformSurfaceCapture::m_active'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_active', value, bool)
    #  writes the data member bool QPlatformSurfaceCapture::m_active
    self.uglySide.call(
        'ritual_set_23QPlatformSurfaceCapture8m_active', value,
    )

  @m_ignoreCursor.SET
  def _setM_ignoreCursor(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPlatformSurfaceCapture::m_ignoreCursor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_ignoreCursor', value, bool)
    #  writes the data member bool QPlatformSurfaceCapture::m_ignoreCursor
    self.uglySide.call(
        'ritual_set_23QPlatformSurfaceCapture14m_ignoreCursor', value,
    )

  @m_ignoreDropShadow.SET
  def _setM_ignoreDropShadow(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QPlatformSurfaceCapture::m_ignoreDropShadow'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_ignoreDropShadow', value, bool)
    #  writes the data member bool
    #      QPlatformSurfaceCapture::m_ignoreDropShadow
    self.uglySide.call(
        'ritual_set_23QPlatformSurfaceCapture18m_ignoreDropShadow', value,
    )

  @overload(bool)
  def setActive(self, active: bool) -> None:
    """
    Calls Qt's 'void QPlatformSurfaceCapture::setActive(bool active)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformsurfacecapture.html#setActive

    Parameters
    ----------

    active : bool
      Passed on as it is.
    """
    #  void QPlatformSurfaceCapture::setActive(bool active)
    ritual = 'ritual_ZN23QPlatformSurfaceCapture9setActiveEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QPlatformSurfaceCapture9setActiveEb'
    self.uglySide.call(ritual, active)

  @overload(float)
  @overload(NoneType)
  def setFrameRate(self, frameRate: Optional[float]) -> None:
    """
    Calls Qt's 'void
    QPlatformSurfaceCapture::setFrameRate(std::optional<qreal> a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformsurfacecapture.html#setFrameRate

    Parameters
    ----------

    frameRate : Optional[float]
      Passed on as it is. None is passed on as no value.
    """
    #  void QPlatformSurfaceCapture::setFrameRate(std::optional<qreal> a0)
    frameRate = self._memoryOf(
        None if frameRate is None else [frameRate], ctypes.c_double)
    self.uglySide.call(
        'ritual_ZN23QPlatformSurfaceCapture12setFrameRateESt8optionalIdE',
        frameRate[0],
    )

  @overload(bool)
  def setIgnoreCursor(self, ignore: bool) -> None:
    """
    Calls Qt's 'void QPlatformSurfaceCapture::setIgnoreCursor(bool a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformsurfacecapture.html#setIgnoreCursor

    Parameters
    ----------

    ignore : bool
      Passed on as it is.
    """
    #  void QPlatformSurfaceCapture::setIgnoreCursor(bool a0)
    self.uglySide.call(
        'ritual_ZN23QPlatformSurfaceCapture15setIgnoreCursorEb', ignore,
    )

  @overload(bool)
  def setIgnoreDropShadow(self, ignore: bool) -> None:
    """
    Calls Qt's 'void QPlatformSurfaceCapture::setIgnoreDropShadow(bool a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformsurfacecapture.html#setIgnoreDropShadow

    Parameters
    ----------

    ignore : bool
      Passed on as it is.
    """
    #  void QPlatformSurfaceCapture::setIgnoreDropShadow(bool a0)
    self.uglySide.call(
        'ritual_ZN23QPlatformSurfaceCapture19setIgnoreDropShadowEb', ignore,
    )

  @overload(bool)
  @abstract
  def setActiveInternal(self, active: bool) -> bool:
    """
    Qt's 'bool QPlatformSurfaceCapture::setActiveInternal(bool a0)', an
    abstract method: a class built on QPlatformSurfaceCapture writes it, and
    Qt calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformsurfacecapture.html#setActiveInternal

    Parameters
    ----------

    active : bool
      Passed on as it is.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QPlatformSurfaceCapture::QPlatformSurfaceCapture(Source
    initialSource)': the class is abstract, so C++ cannot make one, and the
    Cute++ class does not fill in every function it leaves open.
    """
    raise NotImplementedError(
        "'QPlatformSurfaceCapture.__init__' has no cute function yet. Qt's "
        "'QPlatformSurfaceCapture::QPlatformSurfaceCapture(Source "
        "initialSource)': the class is abstract, so C++ cannot make one, "
        "and the Cute++ class does not fill in every function it leaves "
        "open.")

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

  @overload(Error, str)
  def updateError(self, error: Error, errorString: str) -> None:
    """
    Calls Qt's 'void QPlatformSurfaceCapture::updateError(Error error, const
    QString &errorString)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformsurfacecapture.html#updateError

    Parameters
    ----------

    error : Error
      Passed on as its number.

    errorString : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QPlatformSurfaceCapture::updateError(Error error, const QString
    #      &errorString)
    self.uglySide.call(
        'ritual_ZN23QPlatformSurfaceCapture11updateErrorENS_5ErrorERK7QStri'
        'ng',
        error.value, errorString,
    )

  @overload(QCapturableWindow)
  def sourceChanged(self, a0: QCapturableWindow) -> None:
    """
    Calls Qt's 'void QPlatformSurfaceCapture::sourceChanged(WindowSource
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformsurfacecapture.html#sourceChanged

    Parameters
    ----------

    a0 : QCapturableWindow
      Passed on as a value: Qt reads the C++ QCapturableWindow, which stays
      Python's own.
    """
    #  void QPlatformSurfaceCapture::sourceChanged(WindowSource a0)
    self.uglySide.call(
        'ritual_ZN23QPlatformSurfaceCapture13sourceChangedE17QCapturableWin'
        'dow',
        self._valueOf(a0),
    )

  @overload(QScreen)
  @overload(NoneType)
  def sourceChanged(self, a0: Optional[QScreen]) -> None:
    """
    Calls Qt's 'void QPlatformSurfaceCapture::sourceChanged(ScreenSource
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformsurfacecapture.html#sourceChanged

    Parameters
    ----------

    a0 : Optional[QScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPlatformSurfaceCapture::sourceChanged(ScreenSource a0)
    self.uglySide.call(
        'ritual_ZN23QPlatformSurfaceCapture13sourceChangedE8QPointerI7QScre'
        'enE',
        self._addressOf(a0),
    )

  @overload(Error, str)
  def errorOccurred(self, error: Error, errorString: str) -> None:
    """
    Calls Qt's 'void QPlatformSurfaceCapture::errorOccurred(Error error,
    QString errorString)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformsurfacecapture.html#errorOccurred

    Parameters
    ----------

    error : Error
      Passed on as its number.

    errorString : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QPlatformSurfaceCapture::errorOccurred(Error error, QString
    #      errorString)
    self.uglySide.call(
        'ritual_ZN23QPlatformSurfaceCapture13errorOccurredENS_5ErrorE7QStri'
        'ng',
        error.value, errorString,
    )

  @overload(float)
  @overload(NoneType)
  def frameRateChanged(self, a0: Optional[float]) -> None:
    """
    Calls Qt's 'void
    QPlatformSurfaceCapture::frameRateChanged(std::optional<qreal> a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformsurfacecapture.html#frameRateChanged

    Parameters
    ----------

    a0 : Optional[float]
      Passed on as it is. None is passed on as no value.
    """
    #  void QPlatformSurfaceCapture::frameRateChanged(std::optional<qreal>
    #      a0)
    a0 = self._memoryOf(None if a0 is None else [a0], ctypes.c_double)
    self.uglySide.call(
        'ritual_ZN23QPlatformSurfaceCapture16frameRateChangedESt8optionalId'
        'E',
        a0[0],
    )

  @staticmethod
  def checkScreenWithError(*__, **_) -> Never:
    """
    Qt's 'bool QPlatformSurfaceCapture::checkScreenWithError(ScreenSource
    &screen)': names 'QPlatformSurfaceCapture::ScreenSource', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QPlatformSurfaceCapture.checkScreenWithError' has no cute "
        "function yet. Qt's 'bool "
        "QPlatformSurfaceCapture::checkScreenWithError(ScreenSource "
        "&screen)': names 'QPlatformSurfaceCapture::ScreenSource', which "
        "has no cute class yet.")

  @staticmethod
  def setSource(*__, **_) -> Never:
    """
    Qt's 'void QPlatformSurfaceCapture::setSource(Source source)': takes a
    type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QPlatformSurfaceCapture.setSource' has no cute function yet. Qt's "
        "'void QPlatformSurfaceCapture::setSource(Source source)': takes a "
        "type Python has no way to hand over yet.")

  @staticmethod
  def source(*__, **_) -> Never:
    """
    - Qt's 'Source QPlatformSurfaceCapture::source() const': gives a type
      Python has no way to take yet.
    - Qt's 'QPlatformSurfaceCapture::source': a template: a pattern and no
      single function.
    """
    raise NotImplementedError(
        "'QPlatformSurfaceCapture.source' has no cute function yet. Qt's "
        "'Source QPlatformSurfaceCapture::source() const': gives a type "
        "Python has no way to take yet. Qt's "
        "'QPlatformSurfaceCapture::source': a template: a pattern and no "
        "single function.")
