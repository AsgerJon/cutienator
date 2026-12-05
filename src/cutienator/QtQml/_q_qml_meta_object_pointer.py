"""
QQmlMetaObjectPointer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlpropertycache_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlMetaObjectPointer to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaObject = WAIT['QMetaObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlMetaObjectPointer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlMetaObjectPointer: a plain Python object standing
  in front of one C++ QQmlMetaObjectPointer.

  C++ hands a QQmlMetaObjectPointer around as a copy, so every C++
  QQmlMetaObjectPointer behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlMetaObjectPointer that has a ritual and that
  Python can call so far, 4 names in all: 'setSharedOnce', 'metaObject',
  'isShared', 'isNull'. It can be made from Python, in 3 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlMetaObjectPointer::~QQmlMetaObjectPointer()': the destructor:
    Python removes its C++ QQmlMetaObjectPointer by it, and has no other use
    for it.

  What has no ritual
  ------------------

  3 of the 11 functions Qt declares: 3 forbidden.

  What to expect
  --------------

  - The C++ QQmlMetaObjectPointer is created at the first use, not by
    'QQmlMetaObjectPointer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlMetaObjectPointer back gives a copy the ritual
    made for Python, in a new cute QQmlMetaObjectPointer.
  """

  #  The enums Qt writes inside QQmlMetaObjectPointer, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class Tag(CuteNum):
    """
    The enum 'QQmlMetaObjectPointer::Tag' of Qt, with the 2 names Qt gives in
    it.
    """

    Static = Kee[int](0)
    Shared = Kee[int](1)

  #  The classes Qt writes inside QQmlMetaObjectPointer, each a class in here
  #  as in C++.

  class SharedHolder(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlMetaObjectPointer::SharedHolder: a plain Python
    object standing in front of one C++ QQmlMetaObjectPointer::SharedHolder.

    What exists
    -----------

    No function of Qt's QQmlMetaObjectPointer::SharedHolder yet. It can be
    made from Python, in 1 way; see '__init__'. The data members of Qt's
    QQmlMetaObjectPointer::SharedHolder that Python can read are attributes,
    1 in all: 'metaObject'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlMetaObjectPointer::SharedHolder::~SharedHolder()': the
      destructor: Python never removes a C++
      QQmlMetaObjectPointer::SharedHolder.

    What has no ritual
    ------------------

    4 of the 6 functions Qt declares: 4 forbidden.

    What to expect
    --------------

    - The C++ QQmlMetaObjectPointer::SharedHolder is created at the first
      use, not by 'QQmlMetaObjectPointer::SharedHolder(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QQmlMetaObjectPointer::SharedHolder.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QMetaObject = WAIT['QMetaObject']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlMetaObjectPointer::SharedHolder'

    #  What C++ makes a QQmlMetaObjectPointer::SharedHolder of, unasked,
    #  where a QQmlMetaObjectPointer::SharedHolder is taken: the one argument
    #  of each constructor Qt does not declare 'explicit'. A call given one
    #  of these where a QQmlMetaObjectPointer::SharedHolder is taken makes
    #  one of it; see 'CuteSpace'.
    __implicit_from__ = ('QMetaObject',)

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlMetaObjectPointer::SharedHolder, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    metaObject = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @metaObject.GET
    def _getMetaObject(self) -> Optional[QMetaObject]:
      """
      Reads Qt's data member 'QMetaObject *
      QQmlMetaObjectPointer::SharedHolder::metaObject'.
      """
      #  reads the data member QMetaObject *
      #      QQmlMetaObjectPointer::SharedHolder::metaObject
      address = self.uglySide.call(
          'ritual_get_21QQmlMetaObjectPointer12SharedHolder10metaObject',
      )
      from ..QtCore import QMetaObject
      return QMetaObject._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @metaObject.SET
    def _setMetaObject(self, value: QMetaObject) -> None:
      """
      Writes Qt's data member 'QMetaObject *
      QQmlMetaObjectPointer::SharedHolder::metaObject'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QMetaObject
      if not isinstance(value, (QMetaObject, NoneType)):
        raise TypeException('metaObject', value, QMetaObject, NoneType)
      #  writes the data member QMetaObject *
      #      QQmlMetaObjectPointer::SharedHolder::metaObject
      self.uglySide.call(
          'ritual_set_21QQmlMetaObjectPointer12SharedHolder10metaObject',
          self._addressOf(value, 'QMetaObject'),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QMetaObject)
    @overload(NoneType)
    def __init__(self, shared: Optional[QMetaObject]) -> None:
      """
      Notes what was given, for Qt's
      'QQmlMetaObjectPointer::SharedHolder::SharedHolder(QMetaObject
      *shared)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlmetaobjectpointer-sharedholder.html

      Parameters
      ----------

      shared : Optional[QMetaObject]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QQmlMetaObjectPointer::SharedHolder::SharedHolder(QMetaObject
      #      *shared)
      self._noteCreation(
          QQmlMetaObjectPointer.SharedHolder, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN21QQmlMetaObjectPointer12SharedHolderC1EP11QMetaObj'
              'ect',
              self._addressOf(shared, 'QMetaObject'),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlMetaObjectPointer'

  #  Qt's '~QQmlMetaObjectPointer()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlMetaObjectPointer behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QQmlMetaObjectPointerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQmlMetaObjectPointer::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlmetaobjectpointer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQmlMetaObjectPointer::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QQmlMetaObjectPointer10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def isShared(self) -> bool:
    """
    Calls Qt's 'bool QQmlMetaObjectPointer::isShared() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlmetaobjectpointer.html#isShared
    """
    #  bool QQmlMetaObjectPointer::isShared() const
    return self.uglySide.call('ritual_ZNK21QQmlMetaObjectPointer8isSharedEv')

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QQmlMetaObjectPointer::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlmetaobjectpointer.html#isNull
    """
    #  bool QQmlMetaObjectPointer::isNull() const
    return self.uglySide.call('ritual_ZNK21QQmlMetaObjectPointer6isNullEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QMetaObject)
  @overload(NoneType)
  def setSharedOnce(self, shared: Optional[QMetaObject]) -> None:
    """
    Calls Qt's 'void QQmlMetaObjectPointer::setSharedOnce(QMetaObject
    *shared) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlmetaobjectpointer.html#setSharedOnce

    Parameters
    ----------

    shared : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlMetaObjectPointer::setSharedOnce(QMetaObject *shared) const
    self.uglySide.call(
        'ritual_ZNK21QQmlMetaObjectPointer13setSharedOnceEP11QMetaObject',
        self._addressOf(shared, 'QMetaObject'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlMetaObjectPointer:
    """
    Gives a new QQmlMetaObjectPointer made by Qt's copy constructor: a C++
    QQmlMetaObjectPointer of its own, which Python owns, holding what this
    one holds.
    """
    return QQmlMetaObjectPointer(self)

  def __deepcopy__(self, memo: dict) -> QQmlMetaObjectPointer:
    """As '__copy__': C++ copies a QQmlMetaObjectPointer whole."""
    return QQmlMetaObjectPointer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlMetaObjectPointer::QQmlMetaObjectPointer()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlmetaobjectpointer.html#QQmlMetaObjectPointer
    """
    #  QQmlMetaObjectPointer::QQmlMetaObjectPointer()
    self._noteCreation(QQmlMetaObjectPointer, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN21QQmlMetaObjectPointerC1Ev',
    ))

  @overload(QMetaObject)
  @overload(NoneType)
  def __init__(self, staticMetaObject: Optional[QMetaObject]) -> None:
    """
    Notes what was given, for Qt's
    'QQmlMetaObjectPointer::QQmlMetaObjectPointer(const QMetaObject
    *staticMetaObject)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlmetaobjectpointer.html#QQmlMetaObjectPointer

    Parameters
    ----------

    staticMetaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlMetaObjectPointer::QQmlMetaObjectPointer(const QMetaObject
    #      *staticMetaObject)
    self._noteCreation(QQmlMetaObjectPointer, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN21QQmlMetaObjectPointerC1EPK11QMetaObject',
        self._addressOf(staticMetaObject, 'QMetaObject'),
    ))

  @overload(THIS)
  def __init__(self, other: QQmlMetaObjectPointer) -> None:
    """
    Notes what was given, for Qt's
    'QQmlMetaObjectPointer::QQmlMetaObjectPointer(const QQmlMetaObjectPointer
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlmetaobjectpointer.html#QQmlMetaObjectPointer

    Parameters
    ----------

    other : QQmlMetaObjectPointer
      Passed on as a value: Qt reads the C++ QQmlMetaObjectPointer, which
      stays Python's own.
    """
    #  QQmlMetaObjectPointer::QQmlMetaObjectPointer(const
    #      QQmlMetaObjectPointer &other)
    self._noteCreation(QQmlMetaObjectPointer, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN21QQmlMetaObjectPointerC1ERKS_',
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
