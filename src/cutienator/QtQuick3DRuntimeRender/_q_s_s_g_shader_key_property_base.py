"""
QSSGShaderKeyPropertyBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershaderkeys_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGShaderKeyPropertyBase to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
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

  from ..QtCore import QByteArray, QByteArrayView
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QByteArrayView = WAIT['QByteArrayView']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGShaderKeyPropertyBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGShaderKeyPropertyBase: a plain Python object
  standing in front of one C++ QSSGShaderKeyPropertyBase.

  C++ hands a QSSGShaderKeyPropertyBase around as a copy, so every C++
  QSSGShaderKeyPropertyBase behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGShaderKeyPropertyBase that has a ritual and that
  Python can call so far, 5 names in all: 'getOffset', 'setOffset', 'getIdx',
  'internalToString', 'getBoolValue'. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QSSGShaderKeyPropertyBase that
  Python can read are attributes, 2 in all: 'name', 'offset'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGShaderKeyPropertyBase::~QSSGShaderKeyPropertyBase()': the
    destructor: Python removes its C++ QSSGShaderKeyPropertyBase by it, and
    has no other use for it.

  What has no ritual
  ------------------

  1 of the 10 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QSSGShaderKeyPropertyBase is created at the first use, not by
    'QSSGShaderKeyPropertyBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGShaderKeyPropertyBase back gives a copy the
    ritual made for Python, in a new cute QSSGShaderKeyPropertyBase.
  - Each name of Qt's QSSGShaderKeyPropertyBase that has no cute function
    yet, 'getMaskTemplate', holds a function that raises
    'NotImplementedError', and its docstring says why.
  - Qt's QSSGShaderKeyPropertyBase has static functions beside functions of
    the object at 'internalToString'. Through an object, as in C++, a call
    only a static function takes is handed to it, through the class.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QByteArray, QByteArrayView)
  def getBoolValue(str: QByteArray, name: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool QSSGShaderKeyPropertyBase::getBoolValue(const QByteArray
    &str, const QByteArrayView &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderkeypropertybase.html#getBoolValue

    Parameters
    ----------

    str : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    name : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool QSSGShaderKeyPropertyBase::getBoolValue(const QByteArray &str,
    #      const QByteArrayView &name)
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN25QSSGShaderKeyPropertyBase12getBoolValueERK10QByteArrayR'
        'K14QByteArrayView',
        CuteMixin._valueOf(str), CuteMixin._valueOf(name),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGShaderKeyPropertyBase'

  #  Qt's '~QSSGShaderKeyPropertyBase()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGShaderKeyPropertyBase behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QSSGShaderKeyPropertyBaseD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGShaderKeyPropertyBase, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  name = Field()
  offset = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> QByteArrayView:
    """
    Reads Qt's data member 'QByteArrayView QSSGShaderKeyPropertyBase::name'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGShaderKeyPropertyBase. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArrayView QSSGShaderKeyPropertyBase::name
    address = self.uglySide.call(
        'ritual_get_25QSSGShaderKeyPropertyBase4name',
    )
    from ..QtCore import QByteArrayView
    return QByteArrayView._cuteInside(address, self)

  @offset.GET
  def _getOffset(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGShaderKeyPropertyBase::offset'.
    """
    #  reads the data member quint32 QSSGShaderKeyPropertyBase::offset
    return self.uglySide.call(
        'ritual_get_25QSSGShaderKeyPropertyBase6offset',
    )

  def getOffset(self) -> int:
    """
    Calls Qt's 'quint32 QSSGShaderKeyPropertyBase::getOffset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderkeypropertybase.html#getOffset
    """
    #  quint32 QSSGShaderKeyPropertyBase::getOffset() const
    return self.uglySide.call(
        'ritual_ZNK25QSSGShaderKeyPropertyBase9getOffsetEv',
    )

  def getIdx(self) -> int:
    """
    Calls Qt's 'quint32 QSSGShaderKeyPropertyBase::getIdx() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderkeypropertybase.html#getIdx
    """
    #  quint32 QSSGShaderKeyPropertyBase::getIdx() const
    return self.uglySide.call(
        'ritual_ZNK25QSSGShaderKeyPropertyBase6getIdxEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: QByteArrayView) -> None:
    """
    Writes Qt's data member 'QByteArrayView QSSGShaderKeyPropertyBase::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArrayView
    if not isinstance(value, QByteArrayView):
      raise TypeException('name', value, QByteArrayView)
    #  writes the data member QByteArrayView QSSGShaderKeyPropertyBase::name
    self.uglySide.call(
        'ritual_set_25QSSGShaderKeyPropertyBase4name', self._valueOf(value),
    )

  @offset.SET
  def _setOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGShaderKeyPropertyBase::offset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('offset', value, int)
    #  writes the data member quint32 QSSGShaderKeyPropertyBase::offset
    self.uglySide.call(
        'ritual_set_25QSSGShaderKeyPropertyBase6offset', value,
    )

  @overload(int)
  def setOffset(self, of: int) -> None:
    """
    Calls Qt's 'void QSSGShaderKeyPropertyBase::setOffset(quint32 of)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderkeypropertybase.html#setOffset

    Parameters
    ----------

    of : int
      Passed on as it is.
    """
    #  void QSSGShaderKeyPropertyBase::setOffset(quint32 of)
    self.uglySide.call(
        'ritual_ZN25QSSGShaderKeyPropertyBase9setOffsetEj', of,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGShaderKeyPropertyBase:
    """
    Gives a new QSSGShaderKeyPropertyBase made by Qt's copy constructor: a
    C++ QSSGShaderKeyPropertyBase of its own, which Python owns, holding what
    this one holds.
    """
    return QSSGShaderKeyPropertyBase(self)

  def __deepcopy__(self, memo: dict) -> QSSGShaderKeyPropertyBase:
    """As '__copy__': C++ copies a QSSGShaderKeyPropertyBase whole."""
    return QSSGShaderKeyPropertyBase(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(str)
  @overload(NoneType)
  def __init__(self, inName: Optional[str] = '') -> None:
    """
    Notes what was given, for Qt's
    'QSSGShaderKeyPropertyBase::QSSGShaderKeyPropertyBase(const char
    *inName)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderkeypropertybase.html

    Parameters
    ----------

    inName : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then ''.
    """
    #  QSSGShaderKeyPropertyBase::QSSGShaderKeyPropertyBase(const char
    #      *inName)
    self._noteCreation(QSSGShaderKeyPropertyBase, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN25QSSGShaderKeyPropertyBaseC1EPKc',
        self._bytesOf(inName),
    ))

  @overload(THIS)
  def __init__(self, other: QSSGShaderKeyPropertyBase) -> None:
    """
    Notes what was given, for Qt's
    'QSSGShaderKeyPropertyBase::QSSGShaderKeyPropertyBase(const
    QSSGShaderKeyPropertyBase &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderkeypropertybase.html

    Parameters
    ----------

    other : QSSGShaderKeyPropertyBase
      Passed on as a value: Qt reads the C++ QSSGShaderKeyPropertyBase, which
      stays Python's own.
    """
    #  QSSGShaderKeyPropertyBase::QSSGShaderKeyPropertyBase(const
    #      QSSGShaderKeyPropertyBase &other)
    self._noteCreation(QSSGShaderKeyPropertyBase, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN25QSSGShaderKeyPropertyBaseC1ERKS_',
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

  @overload(QByteArray, QByteArrayView)
  def internalToString(
      self,
      ioStr: QByteArray,
      inBuffer: QByteArrayView,
  ) -> None:
    """
    Calls Qt's 'void QSSGShaderKeyPropertyBase::internalToString(QByteArray
    &ioStr, const QByteArrayView &inBuffer) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderkeypropertybase.html#internalToString

    Parameters
    ----------

    ioStr : QByteArray
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    inBuffer : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  void QSSGShaderKeyPropertyBase::internalToString(QByteArray &ioStr,
    #      const QByteArrayView &inBuffer) const
    self.uglySide.call(
        'ritual_ZNK25QSSGShaderKeyPropertyBase16internalToStringER10QByteAr'
        'rayRK14QByteArrayView',
        self._addressOf(ioStr), self._valueOf(inBuffer),
    )

  @staticmethod
  @overload(QByteArray, QByteArrayView, bool)
  def internalToString(
      ioStr: QByteArray,
      name: QByteArrayView,
      inValue: bool,
  ) -> None:
    """
    Calls Qt's 'void QSSGShaderKeyPropertyBase::internalToString(QByteArray
    &ioStr, const QByteArrayView &name, bool inValue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderkeypropertybase.html#internalToString

    Parameters
    ----------

    ioStr : QByteArray
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    name : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    inValue : bool
      Passed on as it is.
    """
    #  void QSSGShaderKeyPropertyBase::internalToString(QByteArray &ioStr,
    #      const QByteArrayView &name, bool inValue)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN25QSSGShaderKeyPropertyBase16internalToStringER10QByteArr'
        'ayRK14QByteArrayViewb',
        CuteMixin._addressOf(ioStr), CuteMixin._valueOf(name), inValue,
    )

  @overload(QByteArray, QByteArrayView, bool)
  def internalToString(self, *args: object, **kwargs: object) -> None:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QSSGShaderKeyPropertyBase.internalToString(...)', which calls Qt's
    'static void QSSGShaderKeyPropertyBase::internalToString(QByteArray
    &ioStr, const QByteArrayView &name, bool inValue)'.
    """
    return QSSGShaderKeyPropertyBase.internalToString(*args, **kwargs)

  @staticmethod
  def getMaskTemplate(*__, **_) -> Never:
    """
    Qt's 'QSSGShaderKeyPropertyBase::getMaskTemplate': a template: a pattern
    and no single function.
    """
    raise NotImplementedError(
        "'QSSGShaderKeyPropertyBase.getMaskTemplate' has no cute function "
        "yet. Qt's 'QSSGShaderKeyPropertyBase::getMaskTemplate': a "
        "template: a pattern and no single function.")
