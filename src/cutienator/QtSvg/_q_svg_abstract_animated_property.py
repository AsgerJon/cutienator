"""
QSvgAbstractAnimatedProperty binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvganimatedproperty_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSvgAbstractAnimatedProperty to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QVariant
  from . import QSvgEasingInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSvgEasingInterface = WAIT['QSvgEasingInterface']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgAbstractAnimatedProperty(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSvgAbstractAnimatedProperty: a plain Python object
  standing in front of one C++ QSvgAbstractAnimatedProperty.

  What exists
  -----------

  Every function of Qt's QSvgAbstractAnimatedProperty that has a ritual and
  that Python can call so far, 11 names in all: 'setKeyFrames',
  'appendKeyFrame', 'keyFrames', 'appendEasing', 'easingAt',
  'setPropertyName', 'propertyName', 'type', 'interpolatedValue',
  'interpolate', 'createAnimatedProperty'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QSvgAbstractAnimatedProperty
  that Python can read are attributes, 4 in all: 'm_keyFrames',
  'm_interpolatedValue', 'm_propertyName', 'm_type'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgAbstractAnimatedProperty::~QSvgAbstractAnimatedProperty()': the
    destructor: Python never removes a C++ QSvgAbstractAnimatedProperty.

  What has no ritual
  ------------------

  4 of the 17 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QSvgAbstractAnimatedProperty is created at the first use, not by
    'QSvgAbstractAnimatedProperty(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSvgAbstractAnimatedProperty.
  """

  #  The enums Qt writes inside QSvgAbstractAnimatedProperty, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Type(CuteNum):
    """
    The enum 'QSvgAbstractAnimatedProperty::Type' of Qt, with the 4 names Qt
    gives in it.
    """

    Int = Kee[int](0)
    Float = Kee[int](1)
    Color = Kee[int](2)
    Transform = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  def createAnimatedProperty(
      name: str,
  ) -> Optional[QSvgAbstractAnimatedProperty]:
    """
    Calls Qt's 'QSvgAbstractAnimatedProperty
    *QSvgAbstractAnimatedProperty::createAnimatedProperty(const QString
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgabstractanimatedproperty.html

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QSvgAbstractAnimatedProperty]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSvgAbstractAnimatedProperty
    #      *QSvgAbstractAnimatedProperty::createAnimatedProperty(const
    #      QString &name)
    address = Rituals.callFrom(
        'QtSvg',
        'ritual_ZN28QSvgAbstractAnimatedProperty22createAnimatedPropertyERK'
        '7QString',
        name,
    )
    return QSvgAbstractAnimatedProperty._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgAbstractAnimatedProperty'

  #  A C++ QSvgAbstractAnimatedProperty Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgAbstractAnimatedProperty'

  #  The functions Qt calls itself that QSvgAbstractAnimatedProperty is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'interpolate': (
          ('_ZNK28QSvgAbstractAnimatedProperty11interpolateEjd',
           ('nothing', 'nothing', ''),
           (
               ('unsigned int', 'number', ''),
               ('double', 'number', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgAbstractAnimatedProperty, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_keyFrames = Field()
  m_interpolatedValue = Field()
  m_propertyName = Field()
  m_type = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_keyFrames.GET
  def _getM_keyFrames(self) -> QList[float]:
    """
    Reads Qt's data member 'QList<qreal>
    QSvgAbstractAnimatedProperty::m_keyFrames' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSvgAbstractAnimatedProperty. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<qreal>
    #      QSvgAbstractAnimatedProperty::m_keyFrames
    address = self.uglySide.call(
        'ritual_get_28QSvgAbstractAnimatedProperty11m_keyFrames',
    )
    return QList[float]._cuteInside(address, self)

  @m_interpolatedValue.GET
  def _getM_interpolatedValue(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant
    QSvgAbstractAnimatedProperty::m_interpolatedValue' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSvgAbstractAnimatedProperty. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVariant
    #      QSvgAbstractAnimatedProperty::m_interpolatedValue
    address = self.uglySide.call(
        'ritual_get_28QSvgAbstractAnimatedProperty19m_interpolatedValue',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @m_propertyName.GET
  def _getM_propertyName(self) -> str:
    """
    Reads Qt's data member 'QString
    QSvgAbstractAnimatedProperty::m_propertyName'.
    """
    #  reads the data member QString
    #      QSvgAbstractAnimatedProperty::m_propertyName
    return self.uglySide.call(
        'ritual_get_28QSvgAbstractAnimatedProperty14m_propertyName',
    )

  @m_type.GET
  def _getM_type(self) -> Type:
    """
    Reads Qt's data member 'QSvgAbstractAnimatedProperty::Type
    QSvgAbstractAnimatedProperty::m_type'.
    """
    #  reads the data member Type QSvgAbstractAnimatedProperty::m_type
    return QSvgAbstractAnimatedProperty.Type(self.uglySide.call(
        'ritual_get_28QSvgAbstractAnimatedProperty6m_type',
    ))

  def keyFrames(self) -> QList[float]:
    """
    Calls Qt's 'QList<qreal> QSvgAbstractAnimatedProperty::keyFrames()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgabstractanimatedproperty.html#keyFrames

    Returns
    -------

    QList[float]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<qreal> QSvgAbstractAnimatedProperty::keyFrames() const
    address = self.uglySide.call(
        'ritual_ZNK28QSvgAbstractAnimatedProperty9keyFramesEv',
    )
    return QList[float]._cuteOwning(address)

  @overload(int)
  def easingAt(self, i: int) -> Optional[QSvgEasingInterface]:
    """
    Calls Qt's 'const QSvgEasingInterface
    *QSvgAbstractAnimatedProperty::easingAt(unsigned int i) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgabstractanimatedproperty.html#easingAt

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    Optional[QSvgEasingInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QSvgEasingInterface
    #      *QSvgAbstractAnimatedProperty::easingAt(unsigned int i) const
    address = self.uglySide.call(
        'ritual_ZNK28QSvgAbstractAnimatedProperty8easingAtEj', i,
    )
    from . import QSvgEasingInterface
    return QSvgEasingInterface._cuteAt(address)

  def propertyName(self) -> str:
    """
    Calls Qt's 'QStringView QSvgAbstractAnimatedProperty::propertyName()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgabstractanimatedproperty.html#propertyName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QSvgAbstractAnimatedProperty::propertyName() const
    return self.uglySide.call(
        'ritual_ZNK28QSvgAbstractAnimatedProperty12propertyNameEv',
    )

  def type(self) -> Type:
    """
    Calls Qt's 'Type QSvgAbstractAnimatedProperty::type() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgabstractanimatedproperty.html#type

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """
    #  Type QSvgAbstractAnimatedProperty::type() const
    return QSvgAbstractAnimatedProperty.Type(self.uglySide.call(
        'ritual_ZNK28QSvgAbstractAnimatedProperty4typeEv',
    ))

  def interpolatedValue(self) -> QVariant:
    """
    Calls Qt's 'QVariant QSvgAbstractAnimatedProperty::interpolatedValue()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgabstractanimatedproperty.html

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QSvgAbstractAnimatedProperty::interpolatedValue() const
    address = self.uglySide.call(
        'ritual_ZNK28QSvgAbstractAnimatedProperty17interpolatedValueEv',
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_keyFrames.SET
  def _setM_keyFrames(self, value: QList[float]) -> None:
    """
    Writes Qt's data member 'QList<qreal>
    QSvgAbstractAnimatedProperty::m_keyFrames'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[float](value)
    if not isinstance(value, QList[float]):
      raise TypeException('m_keyFrames', value, QList[float])
    #  writes the data member QList<qreal>
    #      QSvgAbstractAnimatedProperty::m_keyFrames
    self.uglySide.call(
        'ritual_set_28QSvgAbstractAnimatedProperty11m_keyFrames',
        self._valueOf(value),
    )

  @m_interpolatedValue.SET
  def _setM_interpolatedValue(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    QSvgAbstractAnimatedProperty::m_interpolatedValue'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_interpolatedValue', value, QVariant)
    #  writes the data member QVariant
    #      QSvgAbstractAnimatedProperty::m_interpolatedValue
    self.uglySide.call(
        'ritual_set_28QSvgAbstractAnimatedProperty19m_interpolatedValue',
        self._valueOf(value),
    )

  @m_propertyName.SET
  def _setM_propertyName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QSvgAbstractAnimatedProperty::m_propertyName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_propertyName', value, str)
    #  writes the data member QString
    #      QSvgAbstractAnimatedProperty::m_propertyName
    self.uglySide.call(
        'ritual_set_28QSvgAbstractAnimatedProperty14m_propertyName', value,
    )

  @m_type.SET
  def _setM_type(self, value: Type) -> None:
    """
    Writes Qt's data member 'QSvgAbstractAnimatedProperty::Type
    QSvgAbstractAnimatedProperty::m_type'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSvgAbstractAnimatedProperty.Type):
      raise TypeException('m_type', value, QSvgAbstractAnimatedProperty.Type)
    #  writes the data member Type QSvgAbstractAnimatedProperty::m_type
    self.uglySide.call(
        'ritual_set_28QSvgAbstractAnimatedProperty6m_type', value.value,
    )

  @overload(QList[float])
  def setKeyFrames(self, keyFrames: QList[float]) -> None:
    """
    Calls Qt's 'void QSvgAbstractAnimatedProperty::setKeyFrames(const
    QList<qreal> &keyFrames)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgabstractanimatedproperty.html#setKeyFrames

    Parameters
    ----------

    keyFrames : QList[float]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QSvgAbstractAnimatedProperty::setKeyFrames(const QList<qreal>
    #      &keyFrames)
    self.uglySide.call(
        'ritual_ZN28QSvgAbstractAnimatedProperty12setKeyFramesERK5QListIdE',
        self._valueOf(keyFrames),
    )

  @overload(str)
  def setPropertyName(self, name: str) -> None:
    """
    Calls Qt's 'void QSvgAbstractAnimatedProperty::setPropertyName(const
    QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgabstractanimatedproperty.html#setPropertyName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QSvgAbstractAnimatedProperty::setPropertyName(const QString
    #      &name)
    self.uglySide.call(
        'ritual_ZN28QSvgAbstractAnimatedProperty15setPropertyNameERK7QStrin'
        'g',
        name,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, Type)
  def __init__(self, name: str, type: Type) -> None:
    """
    Notes what was given, for Qt's
    'QSvgAbstractAnimatedProperty::QSvgAbstractAnimatedProperty(const QString
    &name, Type type)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgabstractanimatedproperty.html

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    type : Type
      Passed on as its number.
    """
    #  QSvgAbstractAnimatedProperty::QSvgAbstractAnimatedProperty(const
    #      QString &name, Type type)
    self._noteCreation(
        QSvgAbstractAnimatedProperty, lambda: Rituals.callFrom(
            'QtSvg',
            'ritual_ZN28QSvgAbstractAnimatedPropertyC1ERK7QStringNS_4TypeE',
            name, type.value,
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

  @overload(float)
  def appendKeyFrame(self, keyFrame: float) -> None:
    """
    Calls Qt's 'void QSvgAbstractAnimatedProperty::appendKeyFrame(qreal
    keyFrame)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgabstractanimatedproperty.html#appendKeyFrame

    Parameters
    ----------

    keyFrame : float
      Passed on as it is.
    """
    #  void QSvgAbstractAnimatedProperty::appendKeyFrame(qreal keyFrame)
    self.uglySide.call(
        'ritual_ZN28QSvgAbstractAnimatedProperty14appendKeyFrameEd',
        keyFrame,
    )

  @overload(QSvgEasingInterface)
  @overload(NoneType)
  def appendEasing(self, easing: Optional[QSvgEasingInterface]) -> None:
    """
    Calls Qt's 'void
    QSvgAbstractAnimatedProperty::appendEasing(QSvgEasingInterfacePtr
    easing)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgabstractanimatedproperty.html#appendEasing

    Parameters
    ----------

    easing : Optional[QSvgEasingInterface]
      Handed over to Qt, which owns the object from here on, as a
      std::unique_ptr<QSvgEasingInterface> of C++; Python must have owned it
      alone. None is passed on as no object.
    """
    #  void QSvgAbstractAnimatedProperty::appendEasing(QSvgEasingInterfacePtr
    #      easing)
    self.uglySide.call(
        'ritual_ZN28QSvgAbstractAnimatedProperty12appendEasingESt10unique_p'
        'trI19QSvgEasingInterfaceSt14default_deleteIS1_EE',
        self._addressOf(easing),
    )

  @overload(int, float)
  @abstract
  def interpolate(self, index: int, t: float) -> None:
    """
    Qt's 'void QSvgAbstractAnimatedProperty::interpolate(uint index, qreal t)
    const', an abstract method: a class built on QSvgAbstractAnimatedProperty
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgabstractanimatedproperty.html#interpolate

    Parameters
    ----------

    index : int
      Passed on as it is.

    t : float
      Passed on as it is.
    """


#  Qt's 'QList<QSvgAbstractAnimatedProperty *>': the list of
#  QSvgAbstractAnimatedProperty, which 'QList[QSvgAbstractAnimatedProperty]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QSvgAbstractAnimatedProperty.
QList.createSpecialization(
    QSvgAbstractAnimatedProperty, 'address',
    make='ritual_list_make_QSvgAbstractAnimatedProperty_ptr',
    add='ritual_list_add_QSvgAbstractAnimatedProperty_ptr',
    size='ritual_list_size_QSvgAbstractAnimatedProperty_ptr',
    at='ritual_list_at_QSvgAbstractAnimatedProperty_ptr',
    drop='ritual_list_drop_QSvgAbstractAnimatedProperty_ptr',
)
