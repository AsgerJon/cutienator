"""
QCss::Declaration binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QCss::Declaration to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QSharedData
from . import QCss

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QRect, QSize, QString
  from . import QBrush, QColor, QIcon, QPalette
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBrush = WAIT['QBrush']
  QColor = WAIT['QColor']
  QPalette = WAIT['QPalette']
  QString = WAIT['QString']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Declaration(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCss::Declaration: a plain Python object standing in
  front of one C++ QCss::Declaration.

  C++ hands a QCss::Declaration around as a copy, so every C++
  QCss::Declaration behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCss::Declaration that has a ritual and that Python
  can call so far, 22 names in all: 'isEmpty', 'colorValue', 'colorValues',
  'brushValue', 'brushValues', 'styleValue', 'styleValues', 'originValue',
  'repeatValue', 'alignmentValue', 'positionValue', 'attachmentValue',
  'styleFeaturesValue', 'intValue', 'realValue', 'sizeValue', 'rectValue',
  'uriValue', 'iconValue', 'borderImageValue', 'borderCollapseValue',
  'dashArray'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCss::Declaration::~Declaration()': the destructor: Python removes
    its C++ QCss::Declaration by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCss::Declaration is created at the first use, not by
    'QCss::Declaration(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCss::Declaration back gives a copy the ritual made
    for Python, in a new cute QCss::Declaration.
  """

  #  The classes Qt writes inside QCss::Declaration, each a class in here as
  #  in C++.

  class DeclarationData(QSharedData):
    """
    The cute side of Qt's QCss::Declaration::DeclarationData: a plain Python
    object standing in front of one C++ QCss::Declaration::DeclarationData.

    It is built on the cute 'QSharedData', as Qt's
    QCss::Declaration::DeclarationData is built on Qt's QSharedData, and has
    everything that class has.

    C++ hands a QCss::Declaration::DeclarationData around as a copy, so every
    C++ QCss::Declaration::DeclarationData behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QCss::Declaration::DeclarationData yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QCss::Declaration::DeclarationData that Python can read are attributes, 6
    in all: 'property', 'propertyId', 'values', 'parsed', 'important',
    'inheritable'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QCss::Declaration::DeclarationData::~DeclarationData()': the
      destructor: Python removes its C++ QCss::Declaration::DeclarationData
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QCss::Declaration::DeclarationData is created at the first use,
      not by 'QCss::Declaration::DeclarationData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCss::Declaration::DeclarationData back gives a
      copy the ritual made for Python, in a new cute
      QCss::Declaration::DeclarationData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCss::Declaration::DeclarationData'

    #  Qt's '~QCss::Declaration::DeclarationData()'. Naming it makes this a
    #  value class: Python owns every C++ QCss::Declaration::DeclarationData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN4QCss11Declaration15DeclarationDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QCss::Declaration::DeclarationData, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    property = Field()
    propertyId = Field()
    values = Field()
    parsed = Field()
    important = Field()
    inheritable = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @property.GET
    def _getProperty(self) -> str:
      """
      Reads Qt's data member 'QString
      QCss::Declaration::DeclarationData::property'.
      """
      #  reads the data member QString
      #      QCss::Declaration::DeclarationData::property
      return self.uglySide.call(
          'ritual_get_4QCss11Declaration15DeclarationData8property',
      )

    @propertyId.GET
    def _getPropertyId(self) -> QCss.Property:
      """
      Reads Qt's data member 'QCss::Property
      QCss::Declaration::DeclarationData::propertyId'.
      """
      #  reads the data member Property
      #      QCss::Declaration::DeclarationData::propertyId
      return QCss.Property(self.uglySide.call(
          'ritual_get_4QCss11Declaration15DeclarationData10propertyId',
      ))

    @values.GET
    def _getValues(self) -> QList[QCss.Value]:
      """
      Reads Qt's data member 'QList<QCss::Value>
      QCss::Declaration::DeclarationData::values' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QCss::Declaration::DeclarationData. It keeps this object alive while it
      is held.
      """
      #  reads the data member QList<Value>
      #      QCss::Declaration::DeclarationData::values
      address = self.uglySide.call(
          'ritual_get_4QCss11Declaration15DeclarationData6values',
      )
      return QList[QCss.Value]._cuteInside(address, self)

    @parsed.GET
    def _getParsed(self) -> QVariant:
      """
      Reads Qt's data member 'QVariant
      QCss::Declaration::DeclarationData::parsed' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QCss::Declaration::DeclarationData. It keeps this object alive while it
      is held.
      """
      #  reads the data member QVariant
      #      QCss::Declaration::DeclarationData::parsed
      address = self.uglySide.call(
          'ritual_get_4QCss11Declaration15DeclarationData6parsed',
      )
      from ..QtCore import QVariant
      return QVariant._cuteInside(address, self)

    @important.GET
    def _getImportant(self) -> bool:
      """
      Reads Qt's data member 'bool
      QCss::Declaration::DeclarationData::important'.
      """
      #  reads the data member bool
      #      QCss::Declaration::DeclarationData::important
      return self.uglySide.call(
          'ritual_get_4QCss11Declaration15DeclarationData9important',
      )

    @inheritable.GET
    def _getInheritable(self) -> bool:
      """
      Reads Qt's data member 'bool
      QCss::Declaration::DeclarationData::inheritable'.
      """
      #  reads the data member bool
      #      QCss::Declaration::DeclarationData::inheritable
      return self.uglySide.call(
          'ritual_get_4QCss11Declaration15DeclarationData11inheritable',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @property.SET
    def _setProperty(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QCss::Declaration::DeclarationData::property'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('property', value, str)
      #  writes the data member QString
      #      QCss::Declaration::DeclarationData::property
      self.uglySide.call(
          'ritual_set_4QCss11Declaration15DeclarationData8property', value,
      )

    @propertyId.SET
    def _setPropertyId(self, value: QCss.Property) -> None:
      """
      Writes Qt's data member 'QCss::Property
      QCss::Declaration::DeclarationData::propertyId'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QCss.Property):
        raise TypeException('propertyId', value, QCss.Property)
      #  writes the data member Property
      #      QCss::Declaration::DeclarationData::propertyId
      self.uglySide.call(
          'ritual_set_4QCss11Declaration15DeclarationData10propertyId',
          value.value,
      )

    @values.SET
    def _setValues(self, value: QList[QCss.Value]) -> None:
      """
      Writes Qt's data member 'QList<QCss::Value>
      QCss::Declaration::DeclarationData::values'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[QCss.Value](value)
      if not isinstance(value, QList[QCss.Value]):
        raise TypeException('values', value, QList[QCss.Value])
      #  writes the data member QList<Value>
      #      QCss::Declaration::DeclarationData::values
      self.uglySide.call(
          'ritual_set_4QCss11Declaration15DeclarationData6values',
          self._valueOf(value),
      )

    @parsed.SET
    def _setParsed(self, value: QVariant) -> None:
      """
      Writes Qt's data member 'QVariant
      QCss::Declaration::DeclarationData::parsed'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QVariant
      if not isinstance(value, QVariant):
        raise TypeException('parsed', value, QVariant)
      #  writes the data member QVariant
      #      QCss::Declaration::DeclarationData::parsed
      self.uglySide.call(
          'ritual_set_4QCss11Declaration15DeclarationData6parsed',
          self._valueOf(value),
      )

    @important.SET
    def _setImportant(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QCss::Declaration::DeclarationData::important'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('important', value, bool)
      #  writes the data member bool
      #      QCss::Declaration::DeclarationData::important
      self.uglySide.call(
          'ritual_set_4QCss11Declaration15DeclarationData9important', value,
      )

    @inheritable.SET
    def _setInheritable(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QCss::Declaration::DeclarationData::inheritable'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('inheritable', value, bool)
      #  writes the data member bool
      #      QCss::Declaration::DeclarationData::inheritable
      self.uglySide.call(
          'ritual_set_4QCss11Declaration15DeclarationData11inheritable',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DeclarationData:
      """
      Gives a new QCss::Declaration::DeclarationData made by Qt's copy
      constructor: a C++ QCss::Declaration::DeclarationData of its own, which
      Python owns, holding what this one holds.
      """
      return Declaration.DeclarationData(self)

    def __deepcopy__(self, memo: dict) -> DeclarationData:
      """As '__copy__': C++ copies a QCss::Declaration::DeclarationData whole."""
      return Declaration.DeclarationData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QCss::Declaration::DeclarationData::DeclarationData()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcss-declaration-declarationdata.html
      """
      #  QCss::Declaration::DeclarationData::DeclarationData()
      self._noteCreation(
          Declaration.DeclarationData, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN4QCss11Declaration15DeclarationDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Declaration.DeclarationData) -> None:
      """
      Notes what was given, for Qt's
      'QCss::Declaration::DeclarationData::DeclarationData(const
      QCss::Declaration::DeclarationData &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcss-declaration-declarationdata.html

      Parameters
      ----------

      other : Declaration.DeclarationData
        Passed on as a value: Qt reads the C++
        QCss::Declaration::DeclarationData, which stays Python's own.
      """
      #  QCss::Declaration::DeclarationData::DeclarationData(const
      #      QCss::Declaration::DeclarationData &other)
      self._noteCreation(
          Declaration.DeclarationData, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN4QCss11Declaration15DeclarationDataC1ERKS1_',
              self._valueOf(other),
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
  __qt_class__ = 'QCss::Declaration'

  #  Qt's '~QCss::Declaration()'. Naming it makes this a value class: Python
  #  owns every C++ QCss::Declaration behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN4QCss11DeclarationD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QCss::Declaration::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcss-declaration.html#isEmpty
    """
    #  bool QCss::Declaration::isEmpty() const
    return self.uglySide.call('ritual_ZNK4QCss11Declaration7isEmptyEv')

  @overload()
  @overload(QPalette)
  def colorValue(self, pal: Optional[QPalette] = None) -> QColor:
    """
    Calls Qt's 'QColor QCss::Declaration::colorValue(const QPalette &a0)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qcss-declaration.html#colorValue

    Parameters
    ----------

    pal : Optional[QPalette]
      Passed on as a value: Qt reads the C++ QPalette, which stays Python's
      own. May be left out, as in Qt: a new 'QPalette()' is then passed on.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QCss::Declaration::colorValue(const QPalette &a0) const
    if pal is None:
      from . import QPalette
      pal = QPalette()
    address = self.uglySide.call(
        'ritual_ZNK4QCss11Declaration10colorValueERK8QPalette',
        self._valueOf(pal),
    )
    from . import QColor
    return QColor._cuteOwning(address)

  @overload()
  @overload(QPalette)
  def brushValue(self, pal: Optional[QPalette] = None) -> QBrush:
    """
    Calls Qt's 'QBrush QCss::Declaration::brushValue(const QPalette &a0)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qcss-declaration.html#brushValue

    Parameters
    ----------

    pal : Optional[QPalette]
      Passed on as a value: Qt reads the C++ QPalette, which stays Python's
      own. May be left out, as in Qt: a new 'QPalette()' is then passed on.

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  QBrush QCss::Declaration::brushValue(const QPalette &a0) const
    if pal is None:
      from . import QPalette
      pal = QPalette()
    address = self.uglySide.call(
        'ritual_ZNK4QCss11Declaration10brushValueERK8QPalette',
        self._valueOf(pal),
    )
    from . import QBrush
    return QBrush._cuteOwning(address)

  def styleValue(self) -> QCss.BorderStyle:
    """
    Calls Qt's 'BorderStyle QCss::Declaration::styleValue() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcss-declaration.html#styleValue

    Returns
    -------

    QCss.BorderStyle
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QCss.BorderStyle(number)'
      gives.
    """
    #  BorderStyle QCss::Declaration::styleValue() const
    return QCss.BorderStyle(self.uglySide.call(
        'ritual_ZNK4QCss11Declaration10styleValueEv',
    ))

  def originValue(self) -> QCss.Origin:
    """
    Calls Qt's 'Origin QCss::Declaration::originValue() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcss-declaration.html#originValue

    Returns
    -------

    QCss.Origin
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QCss.Origin(number)'
      gives.
    """
    #  Origin QCss::Declaration::originValue() const
    return QCss.Origin(self.uglySide.call(
        'ritual_ZNK4QCss11Declaration11originValueEv',
    ))

  def repeatValue(self) -> QCss.Repeat:
    """
    Calls Qt's 'Repeat QCss::Declaration::repeatValue() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcss-declaration.html#repeatValue

    Returns
    -------

    QCss.Repeat
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QCss.Repeat(number)'
      gives.
    """
    #  Repeat QCss::Declaration::repeatValue() const
    return QCss.Repeat(self.uglySide.call(
        'ritual_ZNK4QCss11Declaration11repeatValueEv',
    ))

  def alignmentValue(self) -> Qt.Alignment:
    """
    Calls Qt's 'Qt::Alignment QCss::Declaration::alignmentValue() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-declaration.html#alignmentValue

    Returns
    -------

    Qt.Alignment
      The value standing for the combination Qt gave back.
    """
    #  Qt::Alignment QCss::Declaration::alignmentValue() const
    return Qt.Alignment(self.uglySide.call(
        'ritual_ZNK4QCss11Declaration14alignmentValueEv',
    ))

  def positionValue(self) -> QCss.PositionMode:
    """
    Calls Qt's 'PositionMode QCss::Declaration::positionValue() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-declaration.html#positionValue

    Returns
    -------

    QCss.PositionMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QCss.PositionMode(number)' gives.
    """
    #  PositionMode QCss::Declaration::positionValue() const
    return QCss.PositionMode(self.uglySide.call(
        'ritual_ZNK4QCss11Declaration13positionValueEv',
    ))

  def attachmentValue(self) -> QCss.Attachment:
    """
    Calls Qt's 'Attachment QCss::Declaration::attachmentValue() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-declaration.html#attachmentValue

    Returns
    -------

    QCss.Attachment
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QCss.Attachment(number)'
      gives.
    """
    #  Attachment QCss::Declaration::attachmentValue() const
    return QCss.Attachment(self.uglySide.call(
        'ritual_ZNK4QCss11Declaration15attachmentValueEv',
    ))

  def styleFeaturesValue(self) -> int:
    """
    Calls Qt's 'int QCss::Declaration::styleFeaturesValue() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-declaration.html#styleFeaturesValue
    """
    #  int QCss::Declaration::styleFeaturesValue() const
    return self.uglySide.call(
        'ritual_ZNK4QCss11Declaration18styleFeaturesValueEv',
    )

  @overload()
  @overload(str)
  @overload(NoneType)
  def intValue(self, unit: Optional[str] = None) -> Tuple[bool, int]:
    """
    Calls Qt's 'bool QCss::Declaration::intValue(int *i, const char *unit)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qcss-declaration.html#intValue

    Parameters
    ----------

    unit : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'i'.
    """
    #  bool QCss::Declaration::intValue(int *i, const char *unit) const
    i = ctypes.c_int()
    given = self.uglySide.call(
        'ritual_ZNK4QCss11Declaration8intValueEPiPKc',
        ctypes.addressof(i), self._bytesOf(unit),
    )
    return given, i.value

  @overload()
  @overload(str)
  @overload(NoneType)
  def realValue(self, unit: Optional[str] = None) -> Tuple[bool, float]:
    """
    Calls Qt's 'bool QCss::Declaration::realValue(qreal *r, const char *unit)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qcss-declaration.html#realValue

    Parameters
    ----------

    unit : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    Returns
    -------

    Tuple[bool, float]
      What Qt gave back. Then what Qt left in 'r'.
    """
    #  bool QCss::Declaration::realValue(qreal *r, const char *unit) const
    r = ctypes.c_double()
    given = self.uglySide.call(
        'ritual_ZNK4QCss11Declaration9realValueEPdPKc',
        ctypes.addressof(r), self._bytesOf(unit),
    )
    return given, r.value

  def sizeValue(self) -> QSize:
    """
    Calls Qt's 'QSize QCss::Declaration::sizeValue() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcss-declaration.html#sizeValue

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QCss::Declaration::sizeValue() const
    address = self.uglySide.call('ritual_ZNK4QCss11Declaration9sizeValueEv')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def rectValue(self) -> QRect:
    """
    Calls Qt's 'QRect QCss::Declaration::rectValue() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcss-declaration.html#rectValue

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QCss::Declaration::rectValue() const
    address = self.uglySide.call('ritual_ZNK4QCss11Declaration9rectValueEv')
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def uriValue(self) -> str:
    """
    Calls Qt's 'QString QCss::Declaration::uriValue() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcss-declaration.html#uriValue

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCss::Declaration::uriValue() const
    return self.uglySide.call('ritual_ZNK4QCss11Declaration8uriValueEv')

  def iconValue(self) -> QIcon:
    """
    Calls Qt's 'QIcon QCss::Declaration::iconValue() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcss-declaration.html#iconValue

    Returns
    -------

    QIcon
      A new cute QIcon around the copy Qt gave back. Python owns it.
    """
    #  QIcon QCss::Declaration::iconValue() const
    address = self.uglySide.call('ritual_ZNK4QCss11Declaration9iconValueEv')
    from . import QIcon
    return QIcon._cuteOwning(address)

  def borderCollapseValue(self) -> bool:
    """
    Calls Qt's 'bool QCss::Declaration::borderCollapseValue() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-declaration.html#borderCollapseValue
    """
    #  bool QCss::Declaration::borderCollapseValue() const
    return self.uglySide.call(
        'ritual_ZNK4QCss11Declaration19borderCollapseValueEv',
    )

  def dashArray(self) -> QList[float]:
    """
    Calls Qt's 'QList<qreal> QCss::Declaration::dashArray() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcss-declaration.html#dashArray

    Returns
    -------

    QList[float]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<qreal> QCss::Declaration::dashArray() const
    address = self.uglySide.call('ritual_ZNK4QCss11Declaration9dashArrayEv')
    return QList[float]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Declaration:
    """
    Gives a new QCss::Declaration made by Qt's copy constructor: a C++
    QCss::Declaration of its own, which Python owns, holding what this one
    holds.
    """
    return Declaration(self)

  def __deepcopy__(self, memo: dict) -> Declaration:
    """As '__copy__': C++ copies a QCss::Declaration whole."""
    return Declaration(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCss::Declaration::Declaration()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-declaration.html#Declaration
    """
    #  QCss::Declaration::Declaration()
    self._noteCreation(Declaration, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss11DeclarationC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Declaration) -> None:
    """
    Notes what was given, for Qt's 'QCss::Declaration::Declaration(const
    QCss::Declaration &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-declaration.html#Declaration

    Parameters
    ----------

    other : Declaration
      Passed on as a value: Qt reads the C++ QCss::Declaration, which stays
      Python's own.
    """
    #  QCss::Declaration::Declaration(const QCss::Declaration &other)
    self._noteCreation(Declaration, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss11DeclarationC1ERKS0_', self._valueOf(other),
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

  @overload(QColor)
  @overload(NoneType)
  @overload(QColor, QPalette)
  @overload(NoneType, QPalette)
  def colorValues(
      self,
      c: Optional[QColor],
      pal: Optional[QPalette] = None,
  ) -> None:
    """
    Calls Qt's 'void QCss::Declaration::colorValues(QColor *c, const QPalette
    &a1) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcss-declaration.html#colorValues

    Parameters
    ----------

    c : Optional[QColor]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pal : Optional[QPalette]
      Passed on as a value: Qt reads the C++ QPalette, which stays Python's
      own. May be left out, as in Qt: a new 'QPalette()' is then passed on.
    """
    #  void QCss::Declaration::colorValues(QColor *c, const QPalette &a1)
    #      const
    if pal is None:
      from . import QPalette
      pal = QPalette()
    self.uglySide.call(
        'ritual_ZNK4QCss11Declaration11colorValuesEP6QColorRK8QPalette',
        self._addressOf(c), self._valueOf(pal),
    )

  @overload(QBrush)
  @overload(NoneType)
  @overload(QBrush, QPalette)
  @overload(NoneType, QPalette)
  def brushValues(
      self,
      c: Optional[QBrush],
      pal: Optional[QPalette] = None,
  ) -> None:
    """
    Calls Qt's 'void QCss::Declaration::brushValues(QBrush *c, const QPalette
    &a1) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcss-declaration.html#brushValues

    Parameters
    ----------

    c : Optional[QBrush]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pal : Optional[QPalette]
      Passed on as a value: Qt reads the C++ QPalette, which stays Python's
      own. May be left out, as in Qt: a new 'QPalette()' is then passed on.
    """
    #  void QCss::Declaration::brushValues(QBrush *c, const QPalette &a1)
    #      const
    if pal is None:
      from . import QPalette
      pal = QPalette()
    self.uglySide.call(
        'ritual_ZNK4QCss11Declaration11brushValuesEP6QBrushRK8QPalette',
        self._addressOf(c), self._valueOf(pal),
    )

  @overload(int)
  @overload(NoneType)
  def styleValues(self, s: Optional[int]) -> None:
    """
    Calls Qt's 'void QCss::Declaration::styleValues(BorderStyle *s) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcss-declaration.html#styleValues

    Parameters
    ----------

    s : Optional[int]
      The address of a 'QCss::BorderStyle', which no cute class stands for,
      as a number: an int, passed on as it is. None is passed on as no
      address.
    """
    #  void QCss::Declaration::styleValues(BorderStyle *s) const
    self.uglySide.call(
        'ritual_ZNK4QCss11Declaration11styleValuesEPNS_11BorderStyleE', s,
    )

  @overload(QString, int, int)
  @overload(QString, int, NoneType)
  @overload(QString, NoneType, int)
  @overload(QString, NoneType, NoneType)
  @overload(NoneType, int, int)
  @overload(NoneType, int, NoneType)
  @overload(NoneType, NoneType, int)
  @overload(NoneType, NoneType, NoneType)
  def borderImageValue(
      self,
      image: Optional[QString],
      h: Optional[int],
      v: Optional[int],
  ) -> int:
    """
    Calls Qt's 'void QCss::Declaration::borderImageValue(QString *image, int
    *cuts, TileMode *h, TileMode *v) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-declaration.html#borderImageValue

    Parameters
    ----------

    image : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    h : Optional[int]
      The address of a 'QCss::TileMode', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    v : Optional[int]
      The address of a 'QCss::TileMode', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    Returns
    -------

    int
      What Qt left in 'cuts', in that order.
    """
    #  void QCss::Declaration::borderImageValue(QString *image, int *cuts,
    #      TileMode *h, TileMode *v) const
    cuts = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZNK4QCss11Declaration16borderImageValueEP7QStringPiPNS_8Til'
        'eModeES5_',
        self._addressOf(image), ctypes.addressof(cuts), h, v,
    )
    return cuts.value


#  Qt's 'QList<QCss::Declaration>': the list of QCss::Declaration, which
#  'QList[Declaration]' gives. It is made here, so that there is one as soon
#  as there can be a QCss::Declaration.
QList.createSpecialization(
    Declaration, 'value',
    make='ritual_list_make_QCss__Declaration',
    add='ritual_list_add_QCss__Declaration',
    size='ritual_list_size_QCss__Declaration',
    at='ritual_list_at_QCss__Declaration',
    drop='ritual_list_drop_QCss__Declaration',
)
