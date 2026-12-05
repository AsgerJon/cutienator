"""
QOpenGLContextVersionData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/6.12.0/QtOpenGL/private/qopenglversionfunctions_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QOpenGLContextVersionData to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QSet
from ..QtGui import QOpenGLContextVersionFunctionHelper

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QOpenGLContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpenGLContext = WAIT['QOpenGLContext']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpenGLContextVersionData(QOpenGLContextVersionFunctionHelper):
  """
  The cute side of Qt's QOpenGLContextVersionData: a plain Python object
  standing in front of one C++ QOpenGLContextVersionData.

  It is built on the cute 'QOpenGLContextVersionFunctionHelper', as Qt's
  QOpenGLContextVersionData is built on Qt's
  QOpenGLContextVersionFunctionHelper, and has everything that class has.

  C++ hands a QOpenGLContextVersionData around as a copy, so every C++
  QOpenGLContextVersionData behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpenGLContextVersionData that has a ritual and that
  Python can call so far, 1 name in all: 'forContext'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QOpenGLContextVersionData that Python can read are attributes, 3 in all:
  'functions', 'functionsStorage', 'externalFunctions'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLContextVersionData::~QOpenGLContextVersionData()': the
    destructor: Python removes its C++ QOpenGLContextVersionData by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QOpenGLContextVersionData is created at the first use, not by
    'QOpenGLContextVersionData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLContextVersionData back gives a copy the
    ritual made for Python, in a new cute QOpenGLContextVersionData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QOpenGLContext)
  @overload(NoneType)
  def forContext(
      context: Optional[QOpenGLContext],
  ) -> Optional[QOpenGLContextVersionData]:
    """
    Calls Qt's 'QOpenGLContextVersionData
    *QOpenGLContextVersionData::forContext(QOpenGLContext *context)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcontextversiondata.html#forContext

    Parameters
    ----------

    context : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QOpenGLContextVersionData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGLContextVersionData
    #      *QOpenGLContextVersionData::forContext(QOpenGLContext *context)
    address = Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN25QOpenGLContextVersionData10forContextEP14QOpenGLContext',
        CuteMixin._addressOf(context),
    )
    return QOpenGLContextVersionData._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLContextVersionData'

  #  Qt's '~QOpenGLContextVersionData()'. Naming it makes this a value class:
  #  Python owns every C++ QOpenGLContextVersionData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QOpenGLContextVersionDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLContextVersionData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  functions = Field()
  functionsStorage = Field()
  externalFunctions = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @functions.GET
  def _getFunctions(
      self,
  ) -> QHash[QOpenGLVersionProfile, QAbstractOpenGLFunctions]:
    """
    Reads Qt's data member 'QHash<QOpenGLVersionProfile,
    QAbstractOpenGLFunctions *> QOpenGLContextVersionData::functions' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QOpenGLContextVersionData. It keeps this object
    alive while it is held.
    """
    #  reads the data member QHash<QOpenGLVersionProfile,
    #      QAbstractOpenGLFunctions *> QOpenGLContextVersionData::functions
    address = self.uglySide.call(
        'ritual_get_25QOpenGLContextVersionData9functions',
    )
    from . import QAbstractOpenGLFunctions
    return QHash[QOpenGLVersionProfile, QAbstractOpenGLFunctions]._cuteInside(address, self)

  @functionsStorage.GET
  def _getFunctionsStorage(self) -> QOpenGLVersionFunctionsStorage:
    """
    Reads Qt's data member 'QOpenGLVersionFunctionsStorage
    QOpenGLContextVersionData::functionsStorage' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QOpenGLContextVersionData. It keeps this object alive while it is held.
    """
    #  reads the data member QOpenGLVersionFunctionsStorage
    #      QOpenGLContextVersionData::functionsStorage
    address = self.uglySide.call(
        'ritual_get_25QOpenGLContextVersionData16functionsStorage',
    )
    from . import QOpenGLVersionFunctionsStorage
    return QOpenGLVersionFunctionsStorage._cuteInside(address, self)

  @externalFunctions.GET
  def _getExternalFunctions(self) -> QSet[QAbstractOpenGLFunctions]:
    """
    Reads Qt's data member 'QSet<QAbstractOpenGLFunctions *>
    QOpenGLContextVersionData::externalFunctions' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QOpenGLContextVersionData. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QAbstractOpenGLFunctions *>
    #      QOpenGLContextVersionData::externalFunctions
    address = self.uglySide.call(
        'ritual_get_25QOpenGLContextVersionData17externalFunctions',
    )
    from . import QAbstractOpenGLFunctions
    return QSet[QAbstractOpenGLFunctions]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @functions.SET
  def _setFunctions(
      self,
      value: QHash[QOpenGLVersionProfile, QAbstractOpenGLFunctions],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QOpenGLVersionProfile,
    QAbstractOpenGLFunctions *> QOpenGLContextVersionData::functions'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QAbstractOpenGLFunctions
    if isinstance(value, (list, tuple)):
      value = QHash[QOpenGLVersionProfile, QAbstractOpenGLFunctions](value)
    if not isinstance(value, QHash[QOpenGLVersionProfile, QAbstractOpenGLFunctions]):
      raise TypeException(
          'functions', value, QHash[QOpenGLVersionProfile, QAbstractOpenGLFunctions])
    #  writes the data member QHash<QOpenGLVersionProfile,
    #      QAbstractOpenGLFunctions *> QOpenGLContextVersionData::functions
    self.uglySide.call(
        'ritual_set_25QOpenGLContextVersionData9functions',
        self._valueOf(value),
    )

  @functionsStorage.SET
  def _setFunctionsStorage(
      self,
      value: QOpenGLVersionFunctionsStorage,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLVersionFunctionsStorage
    QOpenGLContextVersionData::functionsStorage'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLVersionFunctionsStorage
    if not isinstance(value, QOpenGLVersionFunctionsStorage):
      raise TypeException(
          'functionsStorage', value, QOpenGLVersionFunctionsStorage)
    #  writes the data member QOpenGLVersionFunctionsStorage
    #      QOpenGLContextVersionData::functionsStorage
    self.uglySide.call(
        'ritual_set_25QOpenGLContextVersionData16functionsStorage',
        self._valueOf(value),
    )

  @externalFunctions.SET
  def _setExternalFunctions(
      self,
      value: QSet[QAbstractOpenGLFunctions],
  ) -> None:
    """
    Writes Qt's data member 'QSet<QAbstractOpenGLFunctions *>
    QOpenGLContextVersionData::externalFunctions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QAbstractOpenGLFunctions
    if isinstance(value, (list, tuple)):
      value = QSet[QAbstractOpenGLFunctions](value)
    if not isinstance(value, QSet[QAbstractOpenGLFunctions]):
      raise TypeException(
          'externalFunctions', value, QSet[QAbstractOpenGLFunctions])
    #  writes the data member QSet<QAbstractOpenGLFunctions *>
    #      QOpenGLContextVersionData::externalFunctions
    self.uglySide.call(
        'ritual_set_25QOpenGLContextVersionData17externalFunctions',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpenGLContextVersionData:
    """
    Gives a new QOpenGLContextVersionData made by Qt's copy constructor: a
    C++ QOpenGLContextVersionData of its own, which Python owns, holding what
    this one holds.
    """
    return QOpenGLContextVersionData(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLContextVersionData:
    """As '__copy__': C++ copies a QOpenGLContextVersionData whole."""
    return QOpenGLContextVersionData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLContextVersionData::QOpenGLContextVersionData()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcontextversiondata.html
    """
    #  QOpenGLContextVersionData::QOpenGLContextVersionData()
    self._noteCreation(QOpenGLContextVersionData, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN25QOpenGLContextVersionDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QOpenGLContextVersionData) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLContextVersionData::QOpenGLContextVersionData(const
    QOpenGLContextVersionData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcontextversiondata.html

    Parameters
    ----------

    other : QOpenGLContextVersionData
      Passed on as a value: Qt reads the C++ QOpenGLContextVersionData, which
      stays Python's own.
    """
    #  QOpenGLContextVersionData::QOpenGLContextVersionData(const
    #      QOpenGLContextVersionData &other)
    self._noteCreation(QOpenGLContextVersionData, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN25QOpenGLContextVersionDataC1ERKS_',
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
