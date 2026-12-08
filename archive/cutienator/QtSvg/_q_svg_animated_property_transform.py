"""
QSvgAnimatedPropertyTransform binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvganimatedproperty_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSvgAnimatedPropertyTransform to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from . import QSvgAbstractAnimatedProperty


class QSvgAnimatedPropertyTransform(QSvgAbstractAnimatedProperty):
  """
  The cute side of Qt's QSvgAnimatedPropertyTransform: a plain Python object
  standing in front of one C++ QSvgAnimatedPropertyTransform.

  It is built on the cute 'QSvgAbstractAnimatedProperty', as Qt's
  QSvgAnimatedPropertyTransform is built on Qt's
  QSvgAbstractAnimatedProperty, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSvgAnimatedPropertyTransform that has a ritual and
  that Python can call so far, 5 names in all: 'setTransformCount',
  'transformCount', 'appendComponents', 'components', 'interpolate'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QSvgAnimatedPropertyTransform that Python can read are attributes, 2 in
  all: 'm_components', 'm_transformCount'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgAnimatedPropertyTransform::~QSvgAnimatedPropertyTransform()':
    the destructor: Python never removes a C++ QSvgAnimatedPropertyTransform.

  What to expect
  --------------

  - The C++ QSvgAnimatedPropertyTransform is created at the first use, not by
    'QSvgAnimatedPropertyTransform(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSvgAnimatedPropertyTransform.
  """

  #  The classes Qt writes inside QSvgAnimatedPropertyTransform, each a class
  #  in here as in C++.

  class TransformComponent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSvgAnimatedPropertyTransform::TransformComponent:
    a plain Python object standing in front of one C++
    QSvgAnimatedPropertyTransform::TransformComponent.

    C++ hands a QSvgAnimatedPropertyTransform::TransformComponent around as a
    copy, so every C++ QSvgAnimatedPropertyTransform::TransformComponent
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSvgAnimatedPropertyTransform::TransformComponent
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QSvgAnimatedPropertyTransform::TransformComponent that
    Python can read are attributes, 1 in all: 'type'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSvgAnimatedPropertyTransform::TransformComponent::
      ~TransformComponent()': the destructor: Python removes its C++
      QSvgAnimatedPropertyTransform::TransformComponent by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QSvgAnimatedPropertyTransform::TransformComponent is created at
      the first use, not by
      'QSvgAnimatedPropertyTransform::TransformComponent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSvgAnimatedPropertyTransform::TransformComponent
      back gives a copy the ritual made for Python, in a new cute
      QSvgAnimatedPropertyTransform::TransformComponent.
    """

    #  The enums Qt writes inside
    #  QSvgAnimatedPropertyTransform::TransformComponent, each a class in
    #  here as in C++, and the names Qt has for the combinations of its flags
    #  enums.

    class Type(CuteNum):
      """
      The enum 'QSvgAnimatedPropertyTransform::TransformComponent::Type' of
      Qt, with the 5 names Qt gives in it.
      """

      Translate = Kee[int](0)
      Scale = Kee[int](1)
      Rotate = Kee[int](2)
      Skew = Kee[int](3)
      Matrix = Kee[int](4)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSvgAnimatedPropertyTransform::TransformComponent'

    #  Qt's '~QSvgAnimatedPropertyTransform::TransformComponent()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QSvgAnimatedPropertyTransform::TransformComponent behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QSvgAnimatedPropertyTransform18TransformComponentD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QSvgAnimatedPropertyTransform::TransformComponent, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    type = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.GET
    def _getType(self) -> Type:
      """
      Reads Qt's data member
      'QSvgAnimatedPropertyTransform::TransformComponent::Type
      QSvgAnimatedPropertyTransform::TransformComponent::type'.
      """
      #  reads the data member Type
      #      QSvgAnimatedPropertyTransform::TransformComponent::type
      return QSvgAnimatedPropertyTransform.TransformComponent.Type(
          self.uglySide.call(
              'ritual_get_29QSvgAnimatedPropertyTransform18TransformCompone'
              'nt4type',
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.SET
    def _setType(self, value: Type) -> None:
      """
      Writes Qt's data member
      'QSvgAnimatedPropertyTransform::TransformComponent::Type
      QSvgAnimatedPropertyTransform::TransformComponent::type'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSvgAnimatedPropertyTransform.TransformComponent.Type):
        raise TypeException(
            'type', value, QSvgAnimatedPropertyTransform.TransformComponent.Type)
      #  writes the data member Type
      #      QSvgAnimatedPropertyTransform::TransformComponent::type
      self.uglySide.call(
          'ritual_set_29QSvgAnimatedPropertyTransform18TransformComponent4t'
          'ype',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TransformComponent:
      """
      Gives a new QSvgAnimatedPropertyTransform::TransformComponent made by
      Qt's copy constructor: a C++
      QSvgAnimatedPropertyTransform::TransformComponent of its own, which
      Python owns, holding what this one holds.
      """
      return QSvgAnimatedPropertyTransform.TransformComponent(self)

    def __deepcopy__(self, memo: dict) -> TransformComponent:
      """As '__copy__': C++ copies a QSvgAnimatedPropertyTransform::TransformComponent whole."""
      return QSvgAnimatedPropertyTransform.TransformComponent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSvgAnimatedPropertyTransform::TransformComponent::TransformComponent(
      )', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsvganimatedpropertytransform-transformcomponent.html
      """
      #  QSvgAnimatedPropertyTransform::TransformComponent::
      #      TransformComponent()
      self._noteCreation(
          QSvgAnimatedPropertyTransform.TransformComponent,
          lambda: Rituals.callFrom(
              'QtSvg',
              'ritual_ZN29QSvgAnimatedPropertyTransform18TransformComponent'
              'C1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSvgAnimatedPropertyTransform.TransformComponent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSvgAnimatedPropertyTransform::TransformComponent::TransformComponent(
      const QSvgAnimatedPropertyTransform::TransformComponent &other)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsvganimatedpropertytransform-transformcomponent.html

      Parameters
      ----------

      other : QSvgAnimatedPropertyTransform.TransformComponent
        Passed on as a value: Qt reads the C++
        QSvgAnimatedPropertyTransform::TransformComponent, which stays
        Python's own.
      """
      #  QSvgAnimatedPropertyTransform::TransformComponent::
      #      TransformComponent(const
      #      QSvgAnimatedPropertyTransform::TransformComponent &other)
      self._noteCreation(
          QSvgAnimatedPropertyTransform.TransformComponent,
          lambda: Rituals.callFrom(
              'QtSvg',
              'ritual_ZN29QSvgAnimatedPropertyTransform18TransformComponent'
              'C1ERKS0_',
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

  #  Qt's 'QList<QSvgAnimatedPropertyTransform::TransformComponent>': the
  #  list of QSvgAnimatedPropertyTransform::TransformComponent, which
  #  'QList[TransformComponent]' gives. It is made here, so that there is one
  #  as soon as there can be a
  #  QSvgAnimatedPropertyTransform::TransformComponent.
  QList.createSpecialization(
      TransformComponent, 'value',
      make='ritual_list_make_QSvgAnimatedPropertyTransform__TransformComponent',
      add='ritual_list_add_QSvgAnimatedPropertyTransform__TransformComponent',
      size='ritual_list_size_QSvgAnimatedPropertyTransform__TransformComponent',
      at='ritual_list_at_QSvgAnimatedPropertyTransform__TransformComponent',
      drop='ritual_list_drop_QSvgAnimatedPropertyTransform__TransformComponent',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgAnimatedPropertyTransform'

  #  What C++ makes a QSvgAnimatedPropertyTransform of, unasked, where a
  #  QSvgAnimatedPropertyTransform is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QSvgAnimatedPropertyTransform is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('str',)

  #  A C++ QSvgAnimatedPropertyTransform Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgAnimatedPropertyTransform'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgAnimatedPropertyTransform, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_components = Field()
  m_transformCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_components.GET
  def _getM_components(self) -> QList[TransformComponent]:
    """
    Reads Qt's data member
    'QList<QSvgAnimatedPropertyTransform::TransformComponent>
    QSvgAnimatedPropertyTransform::m_components' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSvgAnimatedPropertyTransform. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<TransformComponent>
    #      QSvgAnimatedPropertyTransform::m_components
    address = self.uglySide.call(
        'ritual_get_29QSvgAnimatedPropertyTransform12m_components',
    )
    return QList[QSvgAnimatedPropertyTransform.TransformComponent]._cuteInside(address, self)

  @m_transformCount.GET
  def _getM_transformCount(self) -> int:
    """
    Reads Qt's data member 'quint32
    QSvgAnimatedPropertyTransform::m_transformCount'.
    """
    #  reads the data member quint32
    #      QSvgAnimatedPropertyTransform::m_transformCount
    return self.uglySide.call(
        'ritual_get_29QSvgAnimatedPropertyTransform16m_transformCount',
    )

  def transformCount(self) -> int:
    """
    Calls Qt's 'quint32 QSvgAnimatedPropertyTransform::transformCount()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvganimatedpropertytransform.html#transformCount
    """
    #  quint32 QSvgAnimatedPropertyTransform::transformCount() const
    return self.uglySide.call(
        'ritual_ZNK29QSvgAnimatedPropertyTransform14transformCountEv',
    )

  def components(self) -> QList[TransformComponent]:
    """
    Calls Qt's 'QList<TransformComponent>
    QSvgAnimatedPropertyTransform::components() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvganimatedpropertytransform.html#components

    Returns
    -------

    QList[TransformComponent]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<TransformComponent> QSvgAnimatedPropertyTransform::components()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK29QSvgAnimatedPropertyTransform10componentsEv',
    )
    return QList[QSvgAnimatedPropertyTransform.TransformComponent]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_components.SET
  def _setM_components(self, value: QList[TransformComponent]) -> None:
    """
    Writes Qt's data member
    'QList<QSvgAnimatedPropertyTransform::TransformComponent>
    QSvgAnimatedPropertyTransform::m_components'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSvgAnimatedPropertyTransform.TransformComponent](value)
    if not isinstance(value, QList[QSvgAnimatedPropertyTransform.TransformComponent]):
      raise TypeException(
          'm_components', value, QList[QSvgAnimatedPropertyTransform.TransformComponent])
    #  writes the data member QList<TransformComponent>
    #      QSvgAnimatedPropertyTransform::m_components
    self.uglySide.call(
        'ritual_set_29QSvgAnimatedPropertyTransform12m_components',
        self._valueOf(value),
    )

  @m_transformCount.SET
  def _setM_transformCount(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QSvgAnimatedPropertyTransform::m_transformCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_transformCount', value, int)
    #  writes the data member quint32
    #      QSvgAnimatedPropertyTransform::m_transformCount
    self.uglySide.call(
        'ritual_set_29QSvgAnimatedPropertyTransform16m_transformCount',
        value,
    )

  @overload(int)
  def setTransformCount(self, count: int) -> None:
    """
    Calls Qt's 'void QSvgAnimatedPropertyTransform::setTransformCount(quint32
    count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvganimatedpropertytransform.html

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void QSvgAnimatedPropertyTransform::setTransformCount(quint32 count)
    self.uglySide.call(
        'ritual_ZN29QSvgAnimatedPropertyTransform17setTransformCountEj',
        count,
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

  @overload(str)
  def __init__(self, name: str) -> None:
    """
    Notes what was given, for Qt's
    'QSvgAnimatedPropertyTransform::QSvgAnimatedPropertyTransform(const
    QString &name)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvganimatedpropertytransform.html

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QSvgAnimatedPropertyTransform::QSvgAnimatedPropertyTransform(const
    #      QString &name)
    self._noteCreation(
        QSvgAnimatedPropertyTransform, lambda: Rituals.callFrom(
            'QtSvg', 'ritual_ZN29QSvgAnimatedPropertyTransformC1ERK7QString',
            name,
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

  @overload(QList[TransformComponent])
  def appendComponents(self, components: QList[TransformComponent]) -> None:
    """
    Calls Qt's 'void QSvgAnimatedPropertyTransform::appendComponents(const
    QList<TransformComponent> &components)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvganimatedpropertytransform.html

    Parameters
    ----------

    components : QList[TransformComponent]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QSvgAnimatedPropertyTransform::appendComponents(const
    #      QList<TransformComponent> &components)
    self.uglySide.call(
        'ritual_ZN29QSvgAnimatedPropertyTransform16appendComponentsERK5QLis'
        'tINS_18TransformComponentEE',
        self._valueOf(components),
    )

  @overload(int, float)
  def interpolate(self, index: int, t: float) -> None:
    """
    Calls Qt's 'void QSvgAnimatedPropertyTransform::interpolate(uint index,
    qreal t) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvganimatedpropertytransform.html#interpolate

    Parameters
    ----------

    index : int
      Passed on as it is.

    t : float
      Passed on as it is.
    """
    #  void QSvgAnimatedPropertyTransform::interpolate(uint index, qreal t)
    #      const
    ritual = 'ritual_ZNK29QSvgAnimatedPropertyTransform11interpolateEjd'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK29QSvgAnimatedPropertyTransform11interpolateEjd')
    self.uglySide.call(ritual, index, t)
