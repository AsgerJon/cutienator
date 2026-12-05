"""
QQmlPropertyCapture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljavascriptexpression_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlPropertyCapture to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QQmlJavaScriptExpression

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QObject
  from . import QQmlEngine, QQmlNotifier, QQmlPropertyCache, QQmlPropertyData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaObject = WAIT['QMetaObject']
  QObject = WAIT['QObject']
  QQmlEngine = WAIT['QQmlEngine']
  QQmlNotifier = WAIT['QQmlNotifier']
  QQmlPropertyCache = WAIT['QQmlPropertyCache']
  QQmlPropertyData = WAIT['QQmlPropertyData']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlPropertyCapture(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPropertyCapture: a plain Python object standing
  in front of one C++ QQmlPropertyCapture.

  C++ hands a QQmlPropertyCapture around as a copy, so every C++
  QQmlPropertyCapture behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlPropertyCapture that has a ritual and that
  Python can call so far, 4 names in all: 'captureProperty',
  'captureTranslation', 'captureBindableProperty',
  'captureNonBindableProperty'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QQmlPropertyCapture that Python can
  read are attributes, 4 in all: 'engine', 'expression', 'watcher',
  'errorString'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlPropertyCapture::~QQmlPropertyCapture()': the destructor:
    Python removes its C++ QQmlPropertyCapture by it, and has no other use
    for it.
  - Qt's 'writes the data member QStringList *
    QQmlPropertyCapture::errorString': a data member of a type Python has no
    way to hand over yet.

  What to expect
  --------------

  - The C++ QQmlPropertyCapture is created at the first use, not by
    'QQmlPropertyCapture(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPropertyCapture back gives a copy the ritual made
    for Python, in a new cute QQmlPropertyCapture.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPropertyCapture'

  #  Qt's '~QQmlPropertyCapture()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlPropertyCapture behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QQmlPropertyCaptureD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlPropertyCapture, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  engine = Field()
  expression = Field()
  watcher = Field()
  errorString = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @engine.GET
  def _getEngine(self) -> Optional[QQmlEngine]:
    """
    Reads Qt's data member 'QQmlEngine * QQmlPropertyCapture::engine'.
    """
    #  reads the data member QQmlEngine * QQmlPropertyCapture::engine
    address = self.uglySide.call('ritual_get_19QQmlPropertyCapture6engine')
    from . import QQmlEngine
    return QQmlEngine._cuteAt(address)

  @expression.GET
  def _getExpression(self) -> Optional[QQmlJavaScriptExpression]:
    """
    Reads Qt's data member 'QQmlJavaScriptExpression *
    QQmlPropertyCapture::expression'.
    """
    #  reads the data member QQmlJavaScriptExpression *
    #      QQmlPropertyCapture::expression
    address = self.uglySide.call(
        'ritual_get_19QQmlPropertyCapture10expression',
    )
    return QQmlJavaScriptExpression._cuteAt(address)

  @watcher.GET
  def _getWatcher(self) -> Optional[QQmlJavaScriptExpression.DeleteWatcher]:
    """
    Reads Qt's data member 'QQmlJavaScriptExpression::DeleteWatcher *
    QQmlPropertyCapture::watcher'.
    """
    #  reads the data member QQmlJavaScriptExpression::DeleteWatcher *
    #      QQmlPropertyCapture::watcher
    address = self.uglySide.call('ritual_get_19QQmlPropertyCapture7watcher')
    return QQmlJavaScriptExpression.DeleteWatcher._cuteAt(address)

  @errorString.GET
  def _getErrorString(self) -> Optional[int]:
    """
    Reads Qt's data member 'QStringList * QQmlPropertyCapture::errorString'.
    """
    #  reads the data member QStringList * QQmlPropertyCapture::errorString
    return self.uglySide.call(
        'ritual_get_19QQmlPropertyCapture11errorString',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @engine.SET
  def _setEngine(self, value: QQmlEngine) -> None:
    """
    Writes Qt's data member 'QQmlEngine * QQmlPropertyCapture::engine'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlEngine
    if not isinstance(value, (QQmlEngine, NoneType)):
      raise TypeException('engine', value, QQmlEngine, NoneType)
    #  writes the data member QQmlEngine * QQmlPropertyCapture::engine
    self.uglySide.call(
        'ritual_set_19QQmlPropertyCapture6engine', self._addressOf(value),
    )

  @expression.SET
  def _setExpression(self, value: QQmlJavaScriptExpression) -> None:
    """
    Writes Qt's data member 'QQmlJavaScriptExpression *
    QQmlPropertyCapture::expression'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJavaScriptExpression, NoneType)):
      raise TypeException(
          'expression', value, QQmlJavaScriptExpression, NoneType)
    #  writes the data member QQmlJavaScriptExpression *
    #      QQmlPropertyCapture::expression
    self.uglySide.call(
        'ritual_set_19QQmlPropertyCapture10expression',
        self._addressOf(value, 'QQmlJavaScriptExpression'),
    )

  @watcher.SET
  def _setWatcher(
      self,
      value: QQmlJavaScriptExpression.DeleteWatcher,
  ) -> None:
    """
    Writes Qt's data member 'QQmlJavaScriptExpression::DeleteWatcher *
    QQmlPropertyCapture::watcher'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJavaScriptExpression.DeleteWatcher, NoneType)):
      raise TypeException(
          'watcher', value, QQmlJavaScriptExpression.DeleteWatcher, NoneType)
    #  writes the data member QQmlJavaScriptExpression::DeleteWatcher *
    #      QQmlPropertyCapture::watcher
    self.uglySide.call(
        'ritual_set_19QQmlPropertyCapture7watcher', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlPropertyCapture:
    """
    Gives a new QQmlPropertyCapture made by Qt's copy constructor: a C++
    QQmlPropertyCapture of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlPropertyCapture(self)

  def __deepcopy__(self, memo: dict) -> QQmlPropertyCapture:
    """As '__copy__': C++ copies a QQmlPropertyCapture whole."""
    return QQmlPropertyCapture(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(
      QQmlEngine, QQmlJavaScriptExpression,
      QQmlJavaScriptExpression.DeleteWatcher,
  )
  @overload(QQmlEngine, QQmlJavaScriptExpression, NoneType)
  @overload(QQmlEngine, NoneType, QQmlJavaScriptExpression.DeleteWatcher)
  @overload(QQmlEngine, NoneType, NoneType)
  @overload(
      NoneType, QQmlJavaScriptExpression,
      QQmlJavaScriptExpression.DeleteWatcher,
  )
  @overload(NoneType, QQmlJavaScriptExpression, NoneType)
  @overload(NoneType, NoneType, QQmlJavaScriptExpression.DeleteWatcher)
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      engine: Optional[QQmlEngine],
      e: Optional[QQmlJavaScriptExpression],
      w: Optional[QQmlJavaScriptExpression.DeleteWatcher],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPropertyCapture::QQmlPropertyCapture(QQmlEngine *engine,
    QQmlJavaScriptExpression *e, QQmlJavaScriptExpression::DeleteWatcher
    *w)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertycapture.html#QQmlPropertyCapture

    Parameters
    ----------

    engine : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    e : Optional[QQmlJavaScriptExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    w : Optional[QQmlJavaScriptExpression.DeleteWatcher]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlPropertyCapture::QQmlPropertyCapture(QQmlEngine *engine,
    #      QQmlJavaScriptExpression *e,
    #      QQmlJavaScriptExpression::DeleteWatcher *w)
    self._noteCreation(QQmlPropertyCapture, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN19QQmlPropertyCaptureC1EP10QQmlEngineP24QQmlJavaScriptExp'
        'ressionPNS2_13DeleteWatcherE',
        self._addressOf(engine), self._addressOf(e,
        'QQmlJavaScriptExpression'), self._addressOf(w),
    ))

  @overload(THIS)
  def __init__(self, other: QQmlPropertyCapture) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPropertyCapture::QQmlPropertyCapture(const QQmlPropertyCapture
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertycapture.html#QQmlPropertyCapture

    Parameters
    ----------

    other : QQmlPropertyCapture
      Passed on as a value: Qt reads the C++ QQmlPropertyCapture, which stays
      Python's own.
    """
    #  QQmlPropertyCapture::QQmlPropertyCapture(const QQmlPropertyCapture
    #      &other)
    self._noteCreation(QQmlPropertyCapture, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN19QQmlPropertyCaptureC1ERKS_',
        self._valueOf(other),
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

  @overload(QQmlNotifier)
  @overload(NoneType)
  def captureProperty(self, n: Optional[QQmlNotifier]) -> None:
    """
    Calls Qt's 'void QQmlPropertyCapture::captureProperty(QQmlNotifier *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertycapture.html#captureProperty

    Parameters
    ----------

    n : Optional[QQmlNotifier]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlPropertyCapture::captureProperty(QQmlNotifier *a0)
    self.uglySide.call(
        'ritual_ZN19QQmlPropertyCapture15capturePropertyEP12QQmlNotifier',
        self._addressOf(n),
    )

  @overload(QObject, int, int)
  @overload(NoneType, int, int)
  @overload(QObject, int, int, bool)
  @overload(NoneType, int, int, bool)
  def captureProperty(
      self,
      o: Optional[QObject],
      a1: int,
      a2: int,
      doNotify: bool = True,
  ) -> None:
    """
    Calls Qt's 'void QQmlPropertyCapture::captureProperty(QObject *a0, int
    a1, int a2, bool doNotify)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertycapture.html#captureProperty

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a1 : int
      Passed on as it is.

    a2 : int
      Passed on as it is.

    doNotify : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QQmlPropertyCapture::captureProperty(QObject *a0, int a1, int a2,
    #      bool doNotify)
    self.uglySide.call(
        'ritual_ZN19QQmlPropertyCapture15capturePropertyEP7QObjectiib',
        self._addressOf(o, 'QObject'), a1, a2, doNotify,
    )

  @overload(QObject, QQmlPropertyCache, QQmlPropertyData)
  @overload(QObject, QQmlPropertyCache, NoneType)
  @overload(QObject, NoneType, QQmlPropertyData)
  @overload(QObject, NoneType, NoneType)
  @overload(NoneType, QQmlPropertyCache, QQmlPropertyData)
  @overload(NoneType, QQmlPropertyCache, NoneType)
  @overload(NoneType, NoneType, QQmlPropertyData)
  @overload(NoneType, NoneType, NoneType)
  @overload(QObject, QQmlPropertyCache, QQmlPropertyData, bool)
  @overload(QObject, QQmlPropertyCache, NoneType, bool)
  @overload(QObject, NoneType, QQmlPropertyData, bool)
  @overload(QObject, NoneType, NoneType, bool)
  @overload(NoneType, QQmlPropertyCache, QQmlPropertyData, bool)
  @overload(NoneType, QQmlPropertyCache, NoneType, bool)
  @overload(NoneType, NoneType, QQmlPropertyData, bool)
  @overload(NoneType, NoneType, NoneType, bool)
  def captureProperty(
      self,
      o: Optional[QObject],
      a1: Optional[QQmlPropertyCache],
      a2: Optional[QQmlPropertyData],
      doNotify: bool = True,
  ) -> None:
    """
    Calls Qt's 'void QQmlPropertyCapture::captureProperty(QObject *a0, const
    QQmlPropertyCache *a1, const QQmlPropertyData *a2, bool doNotify)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertycapture.html#captureProperty

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a1 : Optional[QQmlPropertyCache]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a2 : Optional[QQmlPropertyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    doNotify : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QQmlPropertyCapture::captureProperty(QObject *a0, const
    #      QQmlPropertyCache *a1, const QQmlPropertyData *a2, bool doNotify)
    self.uglySide.call(
        'ritual_ZN19QQmlPropertyCapture15capturePropertyEP7QObjectPK17QQmlP'
        'ropertyCachePK16QQmlPropertyDatab',
        self._addressOf(o, 'QObject'), self._addressOf(a1),
        self._addressOf(a2), doNotify,
    )

  def captureTranslation(self) -> None:
    """
    Calls Qt's 'void QQmlPropertyCapture::captureTranslation()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertycapture.html#captureTranslation
    """
    #  void QQmlPropertyCapture::captureTranslation()
    self.uglySide.call(
        'ritual_ZN19QQmlPropertyCapture18captureTranslationEv',
    )

  @overload(QObject, QMetaObject, int)
  @overload(QObject, NoneType, int)
  @overload(NoneType, QMetaObject, int)
  @overload(NoneType, NoneType, int)
  def captureBindableProperty(
      self,
      o: Optional[QObject],
      metaObjectForBindable: Optional[QMetaObject],
      c: int,
  ) -> None:
    """
    Calls Qt's 'void QQmlPropertyCapture::captureBindableProperty(QObject *o,
    const QMetaObject *metaObjectForBindable, int c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertycapture.html#captureBindableProperty

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    metaObjectForBindable : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    c : int
      Passed on as it is.
    """
    #  void QQmlPropertyCapture::captureBindableProperty(QObject *o, const
    #      QMetaObject *metaObjectForBindable, int c)
    self.uglySide.call(
        'ritual_ZN19QQmlPropertyCapture23captureBindablePropertyEP7QObjectP'
        'K11QMetaObjecti',
        self._addressOf(o, 'QObject'), self._addressOf(metaObjectForBindable,
        'QMetaObject'), c,
    )

  @overload(QObject, int, int, bool)
  @overload(NoneType, int, int, bool)
  def captureNonBindableProperty(
      self,
      o: Optional[QObject],
      n: int,
      c: int,
      doNotify: bool,
  ) -> None:
    """
    Calls Qt's 'void QQmlPropertyCapture::captureNonBindableProperty(QObject
    *o, int n, int c, bool doNotify)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertycapture.html

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    n : int
      Passed on as it is.

    c : int
      Passed on as it is.

    doNotify : bool
      Passed on as it is.
    """
    #  void QQmlPropertyCapture::captureNonBindableProperty(QObject *o, int
    #      n, int c, bool doNotify)
    self.uglySide.call(
        'ritual_ZN19QQmlPropertyCapture26captureNonBindablePropertyEP7QObje'
        'ctiib',
        self._addressOf(o, 'QObject'), n, c, doNotify,
    )
