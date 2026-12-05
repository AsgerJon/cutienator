"""
QSGMaterialShaderPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgmaterialshader_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGMaterialShaderPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QHash, QList
from ..QtGui import QRhiShaderResourceBinding, QShader
from . import QSGMaterialShader

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGMaterialShaderPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGMaterialShaderPrivate: a plain Python object
  standing in front of one C++ QSGMaterialShaderPrivate.

  C++ hands a QSGMaterialShaderPrivate around as a copy, so every C++
  QSGMaterialShaderPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSGMaterialShaderPrivate that has a ritual and that
  Python can call so far, 6 names in all: 'q_func', 'get',
  'clearCachedRendererData', 'prepare', 'shader', 'loadShader'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSGMaterialShaderPrivate that Python can read are attributes, 9 in all:
  'q_ptr', 'shaderFileNames', 'flags', 'ubufBinding', 'ubufSize',
  'ubufStages', 'vertexShader', 'fragmentShader', 'masterUniformData'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSGMaterialShader *QSGMaterialShaderPrivate::q_func() const':
    takes in Python what 'QSGMaterialShader
    *QSGMaterialShaderPrivate::q_func()' takes.
  - Qt's 'const QSGMaterialShaderPrivate *QSGMaterialShaderPrivate::get(const
    QSGMaterialShader *s)': takes in Python what 'QSGMaterialShaderPrivate
    *QSGMaterialShaderPrivate::get(QSGMaterialShader *s)' takes.
  - Qt's 'QSGMaterialShaderPrivate::~QSGMaterialShaderPrivate()': the
    destructor: Python removes its C++ QSGMaterialShaderPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QSGMaterialShaderPrivate is created at the first use, not by
    'QSGMaterialShaderPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGMaterialShaderPrivate back gives a copy the ritual
    made for Python, in a new cute QSGMaterialShaderPrivate.
  """

  #  The classes Qt writes inside QSGMaterialShaderPrivate, each a class in
  #  here as in C++.

  class ShaderStageData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGMaterialShaderPrivate::ShaderStageData: a plain
    Python object standing in front of one C++
    QSGMaterialShaderPrivate::ShaderStageData.

    C++ hands a QSGMaterialShaderPrivate::ShaderStageData around as a copy,
    so every C++ QSGMaterialShaderPrivate::ShaderStageData behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSGMaterialShaderPrivate::ShaderStageData yet. It can
    be made from Python, in 3 ways; see '__init__'. The data members of Qt's
    QSGMaterialShaderPrivate::ShaderStageData that Python can read are
    attributes, 4 in all: 'shader', 'shaderVariant', 'vertexInputLocations',
    'qt_order_attrib_location'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGMaterialShaderPrivate::ShaderStageData::~ShaderStageData()':
      the destructor: Python removes its C++
      QSGMaterialShaderPrivate::ShaderStageData by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QSGMaterialShaderPrivate::ShaderStageData is created at the
      first use, not by 'QSGMaterialShaderPrivate::ShaderStageData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGMaterialShaderPrivate::ShaderStageData back
      gives a copy the ritual made for Python, in a new cute
      QSGMaterialShaderPrivate::ShaderStageData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGMaterialShaderPrivate::ShaderStageData'

    #  What C++ makes a QSGMaterialShaderPrivate::ShaderStageData of,
    #  unasked, where a QSGMaterialShaderPrivate::ShaderStageData is taken:
    #  the one argument of each constructor Qt does not declare 'explicit'. A
    #  call given one of these where a
    #  QSGMaterialShaderPrivate::ShaderStageData is taken makes one of it;
    #  see 'CuteSpace'.
    __implicit_from__ = ('QShader',)

    #  Qt's '~QSGMaterialShaderPrivate::ShaderStageData()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QSGMaterialShaderPrivate::ShaderStageData behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN24QSGMaterialShaderPrivate15ShaderStageDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGMaterialShaderPrivate::ShaderStageData,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    shader = Field()
    shaderVariant = Field()
    vertexInputLocations = Field()
    qt_order_attrib_location = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @shader.GET
    def _getShader(self) -> QShader:
      """
      Reads Qt's data member 'QShader
      QSGMaterialShaderPrivate::ShaderStageData::shader' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSGMaterialShaderPrivate::ShaderStageData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QShader
      #      QSGMaterialShaderPrivate::ShaderStageData::shader
      address = self.uglySide.call(
          'ritual_get_24QSGMaterialShaderPrivate15ShaderStageData6shader',
      )
      return QShader._cuteInside(address, self)

    @shaderVariant.GET
    def _getShaderVariant(self) -> QShader.Variant:
      """
      Reads Qt's data member 'QShader::Variant
      QSGMaterialShaderPrivate::ShaderStageData::shaderVariant'.
      """
      #  reads the data member QShader::Variant
      #      QSGMaterialShaderPrivate::ShaderStageData::shaderVariant
      return QShader.Variant(self.uglySide.call(
          'ritual_get_24QSGMaterialShaderPrivate15ShaderStageData13shaderVa'
          'riant',
      ))

    @vertexInputLocations.GET
    def _getVertexInputLocations(self) -> QList[int]:
      """
      Reads Qt's data member 'QList<int>
      QSGMaterialShaderPrivate::ShaderStageData::vertexInputLocations' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QSGMaterialShaderPrivate::ShaderStageData. It
      keeps this object alive while it is held.
      """
      #  reads the data member QList<int>
      #      QSGMaterialShaderPrivate::ShaderStageData::vertexInputLocations
      address = self.uglySide.call(
          'ritual_get_24QSGMaterialShaderPrivate15ShaderStageData20vertexIn'
          'putLocations',
      )
      return QList[int]._cuteInside(address, self)

    @qt_order_attrib_location.GET
    def _getQt_order_attrib_location(self) -> int:
      """
      Reads Qt's data member 'int
      QSGMaterialShaderPrivate::ShaderStageData::qt_order_attrib_location'.
      """
      #  reads the data member int
      #      QSGMaterialShaderPrivate::ShaderStageData::
      #      qt_order_attrib_location
      return self.uglySide.call(
          'ritual_get_24QSGMaterialShaderPrivate15ShaderStageData24qt_order'
          '_attrib_location',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @shader.SET
    def _setShader(self, value: QShader) -> None:
      """
      Writes Qt's data member 'QShader
      QSGMaterialShaderPrivate::ShaderStageData::shader'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QShader):
        raise TypeException('shader', value, QShader)
      #  writes the data member QShader
      #      QSGMaterialShaderPrivate::ShaderStageData::shader
      self.uglySide.call(
          'ritual_set_24QSGMaterialShaderPrivate15ShaderStageData6shader',
          self._valueOf(value),
      )

    @shaderVariant.SET
    def _setShaderVariant(self, value: QShader.Variant) -> None:
      """
      Writes Qt's data member 'QShader::Variant
      QSGMaterialShaderPrivate::ShaderStageData::shaderVariant'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QShader.Variant):
        raise TypeException('shaderVariant', value, QShader.Variant)
      #  writes the data member QShader::Variant
      #      QSGMaterialShaderPrivate::ShaderStageData::shaderVariant
      self.uglySide.call(
          'ritual_set_24QSGMaterialShaderPrivate15ShaderStageData13shaderVa'
          'riant',
          value.value,
      )

    @vertexInputLocations.SET
    def _setVertexInputLocations(self, value: QList[int]) -> None:
      """
      Writes Qt's data member 'QList<int>
      QSGMaterialShaderPrivate::ShaderStageData::vertexInputLocations'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[int](value)
      if not isinstance(value, QList[int]):
        raise TypeException('vertexInputLocations', value, QList[int])
      #  writes the data member QList<int>
      #      QSGMaterialShaderPrivate::ShaderStageData::vertexInputLocations
      self.uglySide.call(
          'ritual_set_24QSGMaterialShaderPrivate15ShaderStageData20vertexIn'
          'putLocations',
          self._valueOf(value),
      )

    @qt_order_attrib_location.SET
    def _setQt_order_attrib_location(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSGMaterialShaderPrivate::ShaderStageData::qt_order_attrib_location'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('qt_order_attrib_location', value, int)
      #  writes the data member int
      #      QSGMaterialShaderPrivate::ShaderStageData::
      #      qt_order_attrib_location
      self.uglySide.call(
          'ritual_set_24QSGMaterialShaderPrivate15ShaderStageData24qt_order'
          '_attrib_location',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ShaderStageData:
      """
      Gives a new QSGMaterialShaderPrivate::ShaderStageData made by Qt's copy
      constructor: a C++ QSGMaterialShaderPrivate::ShaderStageData of its
      own, which Python owns, holding what this one holds.
      """
      return QSGMaterialShaderPrivate.ShaderStageData(self)

    def __deepcopy__(self, memo: dict) -> ShaderStageData:
      """As '__copy__': C++ copies a QSGMaterialShaderPrivate::ShaderStageData whole."""
      return QSGMaterialShaderPrivate.ShaderStageData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGMaterialShaderPrivate::ShaderStageData::ShaderStageData()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgmaterialshaderprivate-shaderstagedata.html
      """
      #  QSGMaterialShaderPrivate::ShaderStageData::ShaderStageData()
      self._noteCreation(
          QSGMaterialShaderPrivate.ShaderStageData, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN24QSGMaterialShaderPrivate15ShaderStageDataC1Ev',
          ))

    @overload(QShader)
    def __init__(self, shader: QShader) -> None:
      """
      Notes what was given, for Qt's
      'QSGMaterialShaderPrivate::ShaderStageData::ShaderStageData(const
      QShader &shader)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgmaterialshaderprivate-shaderstagedata.html

      Parameters
      ----------

      shader : QShader
        Passed on as a value: Qt reads the C++ QShader, which stays Python's
        own.
      """
      #  QSGMaterialShaderPrivate::ShaderStageData::ShaderStageData(const
      #      QShader &shader)
      self._noteCreation(
          QSGMaterialShaderPrivate.ShaderStageData, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN24QSGMaterialShaderPrivate15ShaderStageDataC1ERK7QS'
              'hader',
              self._valueOf(shader),
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSGMaterialShaderPrivate.ShaderStageData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSGMaterialShaderPrivate::ShaderStageData::ShaderStageData(const
      QSGMaterialShaderPrivate::ShaderStageData &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgmaterialshaderprivate-shaderstagedata.html

      Parameters
      ----------

      other : QSGMaterialShaderPrivate.ShaderStageData
        Passed on as a value: Qt reads the C++
        QSGMaterialShaderPrivate::ShaderStageData, which stays Python's own.
      """
      #  QSGMaterialShaderPrivate::ShaderStageData::ShaderStageData(const
      #      QSGMaterialShaderPrivate::ShaderStageData &other)
      self._noteCreation(
          QSGMaterialShaderPrivate.ShaderStageData, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN24QSGMaterialShaderPrivate15ShaderStageDataC1ERKS0_',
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

  @staticmethod
  @overload(QSGMaterialShader)
  @overload(NoneType)
  def get(
      s: Optional[QSGMaterialShader],
  ) -> Optional[QSGMaterialShaderPrivate]:
    """
    Calls Qt's 'QSGMaterialShaderPrivate
    *QSGMaterialShaderPrivate::get(QSGMaterialShader *s)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgmaterialshaderprivate.html#get

    Parameters
    ----------

    s : Optional[QSGMaterialShader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGMaterialShaderPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGMaterialShaderPrivate
    #      *QSGMaterialShaderPrivate::get(QSGMaterialShader *s)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN24QSGMaterialShaderPrivate3getEP17QSGMaterialShader',
        CuteMixin._addressOf(s),
    )
    return QSGMaterialShaderPrivate._cuteAt(address)

  @staticmethod
  @overload(str)
  def loadShader(filename: str) -> QShader:
    """
    Calls Qt's 'QShader QSGMaterialShaderPrivate::loadShader(const QString
    &filename)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgmaterialshaderprivate.html#loadShader

    Parameters
    ----------

    filename : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QShader
      A new cute QShader around the copy Qt gave back. Python owns it.
    """
    #  QShader QSGMaterialShaderPrivate::loadShader(const QString &filename)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN24QSGMaterialShaderPrivate10loadShaderERK7QString',
        filename,
    )
    return QShader._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGMaterialShaderPrivate'

  #  What C++ makes a QSGMaterialShaderPrivate of, unasked, where a
  #  QSGMaterialShaderPrivate is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QSGMaterialShaderPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSGMaterialShader',)

  #  Qt's '~QSGMaterialShaderPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QSGMaterialShaderPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QSGMaterialShaderPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGMaterialShaderPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  shaderFileNames = Field()
  flags = Field()
  ubufBinding = Field()
  ubufSize = Field()
  ubufStages = Field()
  vertexShader = Field()
  fragmentShader = Field()
  masterUniformData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QSGMaterialShader]:
    """
    Reads Qt's data member 'QSGMaterialShader *
    QSGMaterialShaderPrivate::q_ptr'.
    """
    #  reads the data member QSGMaterialShader *
    #      QSGMaterialShaderPrivate::q_ptr
    address = self.uglySide.call(
        'ritual_get_24QSGMaterialShaderPrivate5q_ptr',
    )
    return QSGMaterialShader._cuteAt(address)

  @shaderFileNames.GET
  def _getShaderFileNames(self) -> QHash[QShader.Stage, str]:
    """
    Reads Qt's data member 'QHash<QShader::Stage, QString>
    QSGMaterialShaderPrivate::shaderFileNames' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSGMaterialShaderPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QShader::Stage, QString>
    #      QSGMaterialShaderPrivate::shaderFileNames
    address = self.uglySide.call(
        'ritual_get_24QSGMaterialShaderPrivate15shaderFileNames',
    )
    return QHash[QShader.Stage, str]._cuteInside(address, self)

  @flags.GET
  def _getFlags(self) -> QSGMaterialShader.Flags:
    """
    Reads Qt's data member 'QSGMaterialShader::Flags
    QSGMaterialShaderPrivate::flags'.
    """
    #  reads the data member QSGMaterialShader::Flags
    #      QSGMaterialShaderPrivate::flags
    return QSGMaterialShader.Flags(self.uglySide.call(
        'ritual_get_24QSGMaterialShaderPrivate5flags',
    ))

  @ubufBinding.GET
  def _getUbufBinding(self) -> int:
    """
    Reads Qt's data member 'int QSGMaterialShaderPrivate::ubufBinding'.
    """
    #  reads the data member int QSGMaterialShaderPrivate::ubufBinding
    return self.uglySide.call(
        'ritual_get_24QSGMaterialShaderPrivate11ubufBinding',
    )

  @ubufSize.GET
  def _getUbufSize(self) -> int:
    """
    Reads Qt's data member 'int QSGMaterialShaderPrivate::ubufSize'.
    """
    #  reads the data member int QSGMaterialShaderPrivate::ubufSize
    return self.uglySide.call(
        'ritual_get_24QSGMaterialShaderPrivate8ubufSize',
    )

  @ubufStages.GET
  def _getUbufStages(self) -> QRhiShaderResourceBinding.StageFlags:
    """
    Reads Qt's data member 'QRhiShaderResourceBinding::StageFlags
    QSGMaterialShaderPrivate::ubufStages'.
    """
    #  reads the data member QRhiShaderResourceBinding::StageFlags
    #      QSGMaterialShaderPrivate::ubufStages
    return QRhiShaderResourceBinding.StageFlags(self.uglySide.call(
        'ritual_get_24QSGMaterialShaderPrivate10ubufStages',
    ))

  @vertexShader.GET
  def _getVertexShader(self) -> Optional[ShaderStageData]:
    """
    Reads Qt's data member 'QSGMaterialShaderPrivate::ShaderStageData *
    QSGMaterialShaderPrivate::vertexShader'.
    """
    #  reads the data member ShaderStageData *
    #      QSGMaterialShaderPrivate::vertexShader
    address = self.uglySide.call(
        'ritual_get_24QSGMaterialShaderPrivate12vertexShader',
    )
    return QSGMaterialShaderPrivate.ShaderStageData._cuteAt(address)

  @fragmentShader.GET
  def _getFragmentShader(self) -> Optional[ShaderStageData]:
    """
    Reads Qt's data member 'QSGMaterialShaderPrivate::ShaderStageData *
    QSGMaterialShaderPrivate::fragmentShader'.
    """
    #  reads the data member ShaderStageData *
    #      QSGMaterialShaderPrivate::fragmentShader
    address = self.uglySide.call(
        'ritual_get_24QSGMaterialShaderPrivate14fragmentShader',
    )
    return QSGMaterialShaderPrivate.ShaderStageData._cuteAt(address)

  @masterUniformData.GET
  def _getMasterUniformData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSGMaterialShaderPrivate::masterUniformData' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGMaterialShaderPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QSGMaterialShaderPrivate::masterUniformData
    address = self.uglySide.call(
        'ritual_get_24QSGMaterialShaderPrivate17masterUniformData',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @overload(QShader.Stage)
  def shader(self, stage: QShader.Stage) -> QShader:
    """
    Calls Qt's 'QShader QSGMaterialShaderPrivate::shader(QShader::Stage
    stage) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgmaterialshaderprivate.html#shader

    Parameters
    ----------

    stage : QShader.Stage
      Passed on as its number.

    Returns
    -------

    QShader
      A new cute QShader around the copy Qt gave back. Python owns it.
    """
    #  QShader QSGMaterialShaderPrivate::shader(QShader::Stage stage) const
    address = self.uglySide.call(
        'ritual_ZNK24QSGMaterialShaderPrivate6shaderEN7QShader5StageE',
        stage.value,
    )
    return QShader._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QSGMaterialShader) -> None:
    """
    Writes Qt's data member 'QSGMaterialShader *
    QSGMaterialShaderPrivate::q_ptr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QSGMaterialShader, NoneType)):
      raise TypeException('q_ptr', value, QSGMaterialShader, NoneType)
    #  writes the data member QSGMaterialShader *
    #      QSGMaterialShaderPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_24QSGMaterialShaderPrivate5q_ptr',
        self._addressOf(value),
    )

  @shaderFileNames.SET
  def _setShaderFileNames(self, value: QHash[QShader.Stage, str]) -> None:
    """
    Writes Qt's data member 'QHash<QShader::Stage, QString>
    QSGMaterialShaderPrivate::shaderFileNames'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QHash[QShader.Stage, str](value)
    if not isinstance(value, QHash[QShader.Stage, str]):
      raise TypeException(
          'shaderFileNames', value, QHash[QShader.Stage, str])
    #  writes the data member QHash<QShader::Stage, QString>
    #      QSGMaterialShaderPrivate::shaderFileNames
    self.uglySide.call(
        'ritual_set_24QSGMaterialShaderPrivate15shaderFileNames',
        self._valueOf(value),
    )

  @flags.SET
  def _setFlags(self, value: QSGMaterialShader.Flags) -> None:
    """
    Writes Qt's data member 'QSGMaterialShader::Flags
    QSGMaterialShaderPrivate::flags'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSGMaterialShader.Flags):
      raise TypeException('flags', value, QSGMaterialShader.Flags)
    #  writes the data member QSGMaterialShader::Flags
    #      QSGMaterialShaderPrivate::flags
    self.uglySide.call(
        'ritual_set_24QSGMaterialShaderPrivate5flags', value.value,
    )

  @ubufBinding.SET
  def _setUbufBinding(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGMaterialShaderPrivate::ubufBinding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ubufBinding', value, int)
    #  writes the data member int QSGMaterialShaderPrivate::ubufBinding
    self.uglySide.call(
        'ritual_set_24QSGMaterialShaderPrivate11ubufBinding', value,
    )

  @ubufSize.SET
  def _setUbufSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGMaterialShaderPrivate::ubufSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ubufSize', value, int)
    #  writes the data member int QSGMaterialShaderPrivate::ubufSize
    self.uglySide.call(
        'ritual_set_24QSGMaterialShaderPrivate8ubufSize', value,
    )

  @ubufStages.SET
  def _setUbufStages(
      self,
      value: QRhiShaderResourceBinding.StageFlags,
  ) -> None:
    """
    Writes Qt's data member 'QRhiShaderResourceBinding::StageFlags
    QSGMaterialShaderPrivate::ubufStages'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiShaderResourceBinding.StageFlags):
      raise TypeException(
          'ubufStages', value, QRhiShaderResourceBinding.StageFlags)
    #  writes the data member QRhiShaderResourceBinding::StageFlags
    #      QSGMaterialShaderPrivate::ubufStages
    self.uglySide.call(
        'ritual_set_24QSGMaterialShaderPrivate10ubufStages', value.value,
    )

  @vertexShader.SET
  def _setVertexShader(self, value: ShaderStageData) -> None:
    """
    Writes Qt's data member 'QSGMaterialShaderPrivate::ShaderStageData *
    QSGMaterialShaderPrivate::vertexShader'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QSGMaterialShaderPrivate.ShaderStageData, NoneType)):
      raise TypeException(
          'vertexShader', value, QSGMaterialShaderPrivate.ShaderStageData, NoneType)
    #  writes the data member ShaderStageData *
    #      QSGMaterialShaderPrivate::vertexShader
    self.uglySide.call(
        'ritual_set_24QSGMaterialShaderPrivate12vertexShader',
        self._addressOf(value),
    )

  @fragmentShader.SET
  def _setFragmentShader(self, value: ShaderStageData) -> None:
    """
    Writes Qt's data member 'QSGMaterialShaderPrivate::ShaderStageData *
    QSGMaterialShaderPrivate::fragmentShader'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QSGMaterialShaderPrivate.ShaderStageData, NoneType)):
      raise TypeException(
          'fragmentShader', value, QSGMaterialShaderPrivate.ShaderStageData, NoneType)
    #  writes the data member ShaderStageData *
    #      QSGMaterialShaderPrivate::fragmentShader
    self.uglySide.call(
        'ritual_set_24QSGMaterialShaderPrivate14fragmentShader',
        self._addressOf(value),
    )

  @masterUniformData.SET
  def _setMasterUniformData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSGMaterialShaderPrivate::masterUniformData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('masterUniformData', value, QByteArray)
    #  writes the data member QByteArray
    #      QSGMaterialShaderPrivate::masterUniformData
    self.uglySide.call(
        'ritual_set_24QSGMaterialShaderPrivate17masterUniformData',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSGMaterialShaderPrivate:
    """
    Gives a new QSGMaterialShaderPrivate made by Qt's copy constructor: a C++
    QSGMaterialShaderPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QSGMaterialShaderPrivate(self)

  def __deepcopy__(self, memo: dict) -> QSGMaterialShaderPrivate:
    """As '__copy__': C++ copies a QSGMaterialShaderPrivate whole."""
    return QSGMaterialShaderPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSGMaterialShader)
  @overload(NoneType)
  def __init__(self, q: Optional[QSGMaterialShader]) -> None:
    """
    Notes what was given, for Qt's
    'QSGMaterialShaderPrivate::QSGMaterialShaderPrivate(QSGMaterialShader
    *q)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgmaterialshaderprivate.html

    Parameters
    ----------

    q : Optional[QSGMaterialShader]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSGMaterialShaderPrivate::QSGMaterialShaderPrivate(QSGMaterialShader
    #      *q)
    self._noteCreation(QSGMaterialShaderPrivate, lambda: Rituals.callFrom(
        'QtQuick',
        'ritual_ZN24QSGMaterialShaderPrivateC1EP17QSGMaterialShader',
        self._addressOf(q),
    ))

  @overload(THIS)
  def __init__(self, other: QSGMaterialShaderPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QSGMaterialShaderPrivate::QSGMaterialShaderPrivate(const
    QSGMaterialShaderPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgmaterialshaderprivate.html

    Parameters
    ----------

    other : QSGMaterialShaderPrivate
      Passed on as a value: Qt reads the C++ QSGMaterialShaderPrivate, which
      stays Python's own.
    """
    #  QSGMaterialShaderPrivate::QSGMaterialShaderPrivate(const
    #      QSGMaterialShaderPrivate &other)
    self._noteCreation(QSGMaterialShaderPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN24QSGMaterialShaderPrivateC1ERKS_',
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

  def q_func(self) -> Optional[QSGMaterialShader]:
    """
    Calls Qt's 'QSGMaterialShader *QSGMaterialShaderPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgmaterialshaderprivate.html#q_func

    Returns
    -------

    Optional[QSGMaterialShader]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGMaterialShader *QSGMaterialShaderPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN24QSGMaterialShaderPrivate6q_funcEv',
    )
    return QSGMaterialShader._cuteAt(address)

  def clearCachedRendererData(self) -> None:
    """
    Calls Qt's 'void QSGMaterialShaderPrivate::clearCachedRendererData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgmaterialshaderprivate.html
    """
    #  void QSGMaterialShaderPrivate::clearCachedRendererData()
    self.uglySide.call(
        'ritual_ZN24QSGMaterialShaderPrivate23clearCachedRendererDataEv',
    )

  @overload(QShader.Variant)
  def prepare(self, vertexShaderVariant: QShader.Variant) -> None:
    """
    Calls Qt's 'void QSGMaterialShaderPrivate::prepare(QShader::Variant
    vertexShaderVariant)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgmaterialshaderprivate.html#prepare

    Parameters
    ----------

    vertexShaderVariant : QShader.Variant
      Passed on as its number.
    """
    #  void QSGMaterialShaderPrivate::prepare(QShader::Variant
    #      vertexShaderVariant)
    self.uglySide.call(
        'ritual_ZN24QSGMaterialShaderPrivate7prepareEN7QShader7VariantE',
        vertexShaderVariant.value,
    )
