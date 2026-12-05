"""
QQmlPropertyToPropertyBinding binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlpropertytopropertybinding_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlPropertyToPropertyBinding to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaProperty
  from . import QQmlAnyBinding, QQmlEngine, QQmlNotifierEndpoint
  from . import QQmlProperty
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaProperty = WAIT['QMetaProperty']
  QQmlEngine = WAIT['QQmlEngine']
  QQmlNotifierEndpoint = WAIT['QQmlNotifierEndpoint']
  QQmlProperty = WAIT['QQmlProperty']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlPropertyToPropertyBinding(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPropertyToPropertyBinding: a plain Python object
  standing in front of one C++ QQmlPropertyToPropertyBinding.

  C++ hands a QQmlPropertyToPropertyBinding around as a copy, so every C++
  QQmlPropertyToPropertyBinding behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQmlPropertyToPropertyBinding that has a ritual and
  that Python can call so far, 2 names in all: 'create', 'doConnectNotify'.
  It can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QQmlPropertyToPropertyBinding that Python can read are attributes, 3
  in all: 'engine', 'sourceObject', 'sourcePropertyIndex'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlPropertyToPropertyBinding::~QQmlPropertyToPropertyBinding()':
    the destructor: Python removes its C++ QQmlPropertyToPropertyBinding by
    it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 6 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QQmlPropertyToPropertyBinding is created at the first use, not by
    'QQmlPropertyToPropertyBinding(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPropertyToPropertyBinding back gives a copy the
    ritual made for Python, in a new cute QQmlPropertyToPropertyBinding.
  - Each name of Qt's QQmlPropertyToPropertyBinding that has no cute function
    yet, 'readSourceValue', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQmlEngine, QQmlProperty, QQmlProperty)
  @overload(NoneType, QQmlProperty, QQmlProperty)
  def create(
      engine: Optional[QQmlEngine],
      source: QQmlProperty,
      target: QQmlProperty,
  ) -> QQmlAnyBinding:
    """
    Calls Qt's 'QQmlAnyBinding
    QQmlPropertyToPropertyBinding::create(QQmlEngine *engine, const
    QQmlProperty &source, const QQmlProperty &target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertytopropertybinding.html#create

    Parameters
    ----------

    engine : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    source : QQmlProperty
      Passed on as a value: Qt reads the C++ QQmlProperty, which stays
      Python's own.

    target : QQmlProperty
      Passed on as a value: Qt reads the C++ QQmlProperty, which stays
      Python's own.

    Returns
    -------

    QQmlAnyBinding
      A new cute QQmlAnyBinding around the copy Qt gave back. Python owns it.
    """
    #  QQmlAnyBinding QQmlPropertyToPropertyBinding::create(QQmlEngine
    #      *engine, const QQmlProperty &source, const QQmlProperty &target)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN29QQmlPropertyToPropertyBinding6createEP10QQmlEngineRK12Q'
        'QmlPropertyS4_',
        CuteMixin._addressOf(engine), CuteMixin._valueOf(source),
        CuteMixin._valueOf(target),
    )
    from . import QQmlAnyBinding
    return QQmlAnyBinding._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPropertyToPropertyBinding'

  #  Qt's '~QQmlPropertyToPropertyBinding()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlPropertyToPropertyBinding behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN29QQmlPropertyToPropertyBindingD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlPropertyToPropertyBinding, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  engine = Field()
  sourceObject = Field()
  sourcePropertyIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @engine.GET
  def _getEngine(self) -> Optional[QQmlEngine]:
    """
    Reads Qt's data member 'QQmlEngine *
    QQmlPropertyToPropertyBinding::engine'.
    """
    #  reads the data member QQmlEngine *
    #      QQmlPropertyToPropertyBinding::engine
    address = self.uglySide.call(
        'ritual_get_29QQmlPropertyToPropertyBinding6engine',
    )
    from . import QQmlEngine
    return QQmlEngine._cuteAt(address)

  @sourceObject.GET
  def _getSourceObject(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject *
    QQmlPropertyToPropertyBinding::sourceObject'.
    """
    #  reads the data member QObject *
    #      QQmlPropertyToPropertyBinding::sourceObject
    address = self.uglySide.call(
        'ritual_get_29QQmlPropertyToPropertyBinding12sourceObject',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @sourcePropertyIndex.GET
  def _getSourcePropertyIndex(self) -> QQmlPropertyIndex:
    """
    Reads Qt's data member 'QQmlPropertyIndex
    QQmlPropertyToPropertyBinding::sourcePropertyIndex' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlPropertyToPropertyBinding. It keeps this object alive while it
    is held.
    """
    #  reads the data member QQmlPropertyIndex
    #      QQmlPropertyToPropertyBinding::sourcePropertyIndex
    address = self.uglySide.call(
        'ritual_get_29QQmlPropertyToPropertyBinding19sourcePropertyIndex',
    )
    from . import QQmlPropertyIndex
    return QQmlPropertyIndex._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @engine.SET
  def _setEngine(self, value: QQmlEngine) -> None:
    """
    Writes Qt's data member 'QQmlEngine *
    QQmlPropertyToPropertyBinding::engine'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQmlEngine
    if not isinstance(value, (QQmlEngine, NoneType)):
      raise TypeException('engine', value, QQmlEngine, NoneType)
    #  writes the data member QQmlEngine *
    #      QQmlPropertyToPropertyBinding::engine
    self.uglySide.call(
        'ritual_set_29QQmlPropertyToPropertyBinding6engine',
        self._addressOf(value),
    )

  @sourceObject.SET
  def _setSourceObject(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject *
    QQmlPropertyToPropertyBinding::sourceObject'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('sourceObject', value, QObject, NoneType)
    #  writes the data member QObject *
    #      QQmlPropertyToPropertyBinding::sourceObject
    self.uglySide.call(
        'ritual_set_29QQmlPropertyToPropertyBinding12sourceObject',
        self._addressOf(value, 'QObject'),
    )

  @sourcePropertyIndex.SET
  def _setSourcePropertyIndex(self, value: QQmlPropertyIndex) -> None:
    """
    Writes Qt's data member 'QQmlPropertyIndex
    QQmlPropertyToPropertyBinding::sourcePropertyIndex'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QQmlPropertyIndex
    if not isinstance(value, QQmlPropertyIndex):
      raise TypeException('sourcePropertyIndex', value, QQmlPropertyIndex)
    #  writes the data member QQmlPropertyIndex
    #      QQmlPropertyToPropertyBinding::sourcePropertyIndex
    self.uglySide.call(
        'ritual_set_29QQmlPropertyToPropertyBinding19sourcePropertyIndex',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlPropertyToPropertyBinding:
    """
    Gives a new QQmlPropertyToPropertyBinding made by Qt's copy constructor:
    a C++ QQmlPropertyToPropertyBinding of its own, which Python owns,
    holding what this one holds.
    """
    return QQmlPropertyToPropertyBinding(self)

  def __deepcopy__(self, memo: dict) -> QQmlPropertyToPropertyBinding:
    """As '__copy__': C++ copies a QQmlPropertyToPropertyBinding whole."""
    return QQmlPropertyToPropertyBinding(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQmlEngine, QQmlProperty)
  @overload(NoneType, QQmlProperty)
  def __init__(
      self,
      engine: Optional[QQmlEngine],
      source: QQmlProperty,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPropertyToPropertyBinding::QQmlPropertyToPropertyBinding(QQmlEngine
    *engine, const QQmlProperty &source)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertytopropertybinding.html

    Parameters
    ----------

    engine : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    source : QQmlProperty
      Passed on as a value: Qt reads the C++ QQmlProperty, which stays
      Python's own.
    """
    #  QQmlPropertyToPropertyBinding::QQmlPropertyToPropertyBinding(
    #      QQmlEngine *engine, const QQmlProperty &source)
    self._noteCreation(
        QQmlPropertyToPropertyBinding, lambda: Rituals.callFrom(
            'QtQml',
            'ritual_ZN29QQmlPropertyToPropertyBindingC1EP10QQmlEngineRK12QQ'
            'mlProperty',
            self._addressOf(engine), self._valueOf(source),
        ))

  @overload(THIS)
  def __init__(self, other: QQmlPropertyToPropertyBinding) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPropertyToPropertyBinding::QQmlPropertyToPropertyBinding(const
    QQmlPropertyToPropertyBinding &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertytopropertybinding.html

    Parameters
    ----------

    other : QQmlPropertyToPropertyBinding
      Passed on as a value: Qt reads the C++ QQmlPropertyToPropertyBinding,
      which stays Python's own.
    """
    #  QQmlPropertyToPropertyBinding::QQmlPropertyToPropertyBinding(const
    #      QQmlPropertyToPropertyBinding &other)
    self._noteCreation(
        QQmlPropertyToPropertyBinding, lambda: Rituals.callFrom(
            'QtQml', 'ritual_ZN29QQmlPropertyToPropertyBindingC1ERKS_',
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

  @overload(QQmlNotifierEndpoint, QMetaProperty)
  @overload(NoneType, QMetaProperty)
  def doConnectNotify(
      self,
      endpoint: Optional[QQmlNotifierEndpoint],
      property: QMetaProperty,
  ) -> None:
    """
    Calls Qt's 'void
    QQmlPropertyToPropertyBinding::doConnectNotify(QQmlNotifierEndpoint
    *endpoint, const QMetaProperty &property)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertytopropertybinding.html#doConnectNotify

    Parameters
    ----------

    endpoint : Optional[QQmlNotifierEndpoint]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    property : QMetaProperty
      Passed on as a value: Qt reads the C++ QMetaProperty, which stays
      Python's own.
    """
    #  void QQmlPropertyToPropertyBinding::doConnectNotify(
    #      QQmlNotifierEndpoint *endpoint, const QMetaProperty &property)
    self.uglySide.call(
        'ritual_ZN29QQmlPropertyToPropertyBinding15doConnectNotifyEP20QQmlN'
        'otifierEndpointRK13QMetaProperty',
        self._addressOf(endpoint, 'QQmlNotifierEndpoint'),
        self._valueOf(property),
    )

  @staticmethod
  def readSourceValue(*__, **_) -> Never:
    """
    Qt's 'QQmlPropertyToPropertyBinding::readSourceValue': a template: a
    pattern and no single function.
    """
    raise NotImplementedError(
        "'QQmlPropertyToPropertyBinding.readSourceValue' has no cute "
        "function yet. Qt's "
        "'QQmlPropertyToPropertyBinding::readSourceValue': a template: a "
        "pattern and no single function.")
