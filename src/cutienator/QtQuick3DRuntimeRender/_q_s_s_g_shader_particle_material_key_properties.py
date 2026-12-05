"""
QSSGShaderParticleMaterialKeyProperties binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderparticleshaderkeys_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGShaderParticleMaterialKeyProperties to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QSSGShaderParticleMaterialKeyProperties(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGShaderParticleMaterialKeyProperties: a plain
  Python object standing in front of one C++
  QSSGShaderParticleMaterialKeyProperties.

  C++ hands a QSSGShaderParticleMaterialKeyProperties around as a copy, so
  every C++ QSSGShaderParticleMaterialKeyProperties behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGShaderParticleMaterialKeyProperties that has a
  ritual and that Python can call so far, 1 name in all: 'init'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGShaderParticleMaterialKeyProperties that Python can read are
  attributes, 8 in all: 'm_stringBufferSizeHint', 'm_isSpriteLinear',
  'm_isColorTableLinear', 'm_hasLighting', 'm_isLineParticle', 'm_isMapped',
  'm_isAnimated', 'm_oitMSAA'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGShaderParticleMaterialKeyProperties::
    ~QSSGShaderParticleMaterialKeyProperties()': the destructor: Python
    removes its C++ QSSGShaderParticleMaterialKeyProperties by it, and has no
    other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QSSGShaderParticleMaterialKeyProperties is created at the first
    use, not by 'QSSGShaderParticleMaterialKeyProperties(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGShaderParticleMaterialKeyProperties back gives a
    copy the ritual made for Python, in a new cute
    QSSGShaderParticleMaterialKeyProperties.
  - Each name of Qt's QSSGShaderParticleMaterialKeyProperties that has no
    cute function yet, 'visitProperties', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QSSGShaderParticleMaterialKeyProperties,
  #  each a class in here as in C++.

  class InitVisitor(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QSSGShaderParticleMaterialKeyProperties::InitVisitor: a plain Python
    object standing in front of one C++
    QSSGShaderParticleMaterialKeyProperties::InitVisitor.

    C++ hands a QSSGShaderParticleMaterialKeyProperties::InitVisitor around
    as a copy, so every C++
    QSSGShaderParticleMaterialKeyProperties::InitVisitor behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGShaderParticleMaterialKeyProperties::InitVisitor
    yet. It can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QSSGShaderParticleMaterialKeyProperties::InitVisitor::~InitVisitor()':
      the destructor: Python removes its C++
      QSSGShaderParticleMaterialKeyProperties::InitVisitor by it, and has no
      other use for it.
    - Qt's 'reads the data member OffsetVisitor
      QSSGShaderParticleMaterialKeyProperties::InitVisitor::offsetVisitor':
      names 'QSSGShaderParticleMaterialKeyProperties::OffsetVisitor', which
      stands beside this class inside
      'QSSGShaderParticleMaterialKeyProperties' and cannot be named from
      here.
    - Qt's 'reads the data member StringSizeVisitor
      QSSGShaderParticleMaterialKeyProperties::InitVisitor::
      stringSizeVisitor': names
      'QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor', which
      stands beside this class inside
      'QSSGShaderParticleMaterialKeyProperties' and cannot be named from
      here.

    What has no ritual
    ------------------

    1 of the 4 functions Qt declares: 1 a template.

    What to expect
    --------------

    - The C++ QSSGShaderParticleMaterialKeyProperties::InitVisitor is created
      at the first use, not by
      'QSSGShaderParticleMaterialKeyProperties::InitVisitor(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QSSGShaderParticleMaterialKeyProperties::InitVisitor back gives a copy
      the ritual made for Python, in a new cute
      QSSGShaderParticleMaterialKeyProperties::InitVisitor.
    - Each name of Qt's QSSGShaderParticleMaterialKeyProperties::InitVisitor
      that has no cute function yet, 'visit', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGShaderParticleMaterialKeyProperties::InitVisitor'

    #  Qt's '~QSSGShaderParticleMaterialKeyProperties::InitVisitor()'. Naming
    #  it makes this a value class: Python owns every C++
    #  QSSGShaderParticleMaterialKeyProperties::InitVisitor behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN39QSSGShaderParticleMaterialKeyProperties11InitVisitorD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> InitVisitor:
      """
      Gives a new QSSGShaderParticleMaterialKeyProperties::InitVisitor made
      by Qt's copy constructor: a C++
      QSSGShaderParticleMaterialKeyProperties::InitVisitor of its own, which
      Python owns, holding what this one holds.
      """
      return QSSGShaderParticleMaterialKeyProperties.InitVisitor(self)

    def __deepcopy__(self, memo: dict) -> InitVisitor:
      """As '__copy__': C++ copies a QSSGShaderParticleMaterialKeyProperties::InitVisitor whole."""
      return QSSGShaderParticleMaterialKeyProperties.InitVisitor(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGShaderParticleMaterialKeyProperties::InitVisitor::InitVisitor()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgshaderparticlematerialkeyproperties-initvisitor.html
      """
      #  QSSGShaderParticleMaterialKeyProperties::InitVisitor::InitVisitor()
      self._noteCreation(
          QSSGShaderParticleMaterialKeyProperties.InitVisitor,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN39QSSGShaderParticleMaterialKeyProperties11InitVisi'
              'torC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSSGShaderParticleMaterialKeyProperties.InitVisitor,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSSGShaderParticleMaterialKeyProperties::InitVisitor::InitVisitor(
      const QSSGShaderParticleMaterialKeyProperties::InitVisitor &other)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgshaderparticlematerialkeyproperties-initvisitor.html

      Parameters
      ----------

      other : QSSGShaderParticleMaterialKeyProperties.InitVisitor
        Passed on as a value: Qt reads the C++
        QSSGShaderParticleMaterialKeyProperties::InitVisitor, which stays
        Python's own.
      """
      #  QSSGShaderParticleMaterialKeyProperties::InitVisitor::
      #      InitVisitor(const
      #      QSSGShaderParticleMaterialKeyProperties::InitVisitor &other)
      self._noteCreation(
          QSSGShaderParticleMaterialKeyProperties.InitVisitor,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN39QSSGShaderParticleMaterialKeyProperties11InitVisi'
              'torC1ERKS0_',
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

    @staticmethod
    def visit(*__, **_) -> Never:
      """
      Qt's 'QSSGShaderParticleMaterialKeyProperties::InitVisitor::visit': a
      template: a pattern and no single function.
      """
      raise NotImplementedError(
          "'QSSGShaderParticleMaterialKeyProperties.InitVisitor.visit' has "
          "no cute function yet. Qt's "
          "'QSSGShaderParticleMaterialKeyProperties::InitVisitor::visit': a "
          "template: a pattern and no single function.")

  class OffsetVisitor(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QSSGShaderParticleMaterialKeyProperties::OffsetVisitor: a plain Python
    object standing in front of one C++
    QSSGShaderParticleMaterialKeyProperties::OffsetVisitor.

    C++ hands a QSSGShaderParticleMaterialKeyProperties::OffsetVisitor around
    as a copy, so every C++
    QSSGShaderParticleMaterialKeyProperties::OffsetVisitor behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's
    QSSGShaderParticleMaterialKeyProperties::OffsetVisitor yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGShaderParticleMaterialKeyProperties::OffsetVisitor that Python can
    read are attributes, 1 in all: 'm_offset'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGShaderParticleMaterialKeyProperties::OffsetVisitor::
      ~OffsetVisitor()': the destructor: Python removes its C++
      QSSGShaderParticleMaterialKeyProperties::OffsetVisitor by it, and has
      no other use for it.

    What has no ritual
    ------------------

    1 of the 4 functions Qt declares: 1 a template.

    What to expect
    --------------

    - The C++ QSSGShaderParticleMaterialKeyProperties::OffsetVisitor is
      created at the first use, not by
      'QSSGShaderParticleMaterialKeyProperties::OffsetVisitor(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QSSGShaderParticleMaterialKeyProperties::OffsetVisitor back gives a
      copy the ritual made for Python, in a new cute
      QSSGShaderParticleMaterialKeyProperties::OffsetVisitor.
    - Each name of Qt's
      QSSGShaderParticleMaterialKeyProperties::OffsetVisitor that has no cute
      function yet, 'visit', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGShaderParticleMaterialKeyProperties::OffsetVisitor'

    #  Qt's '~QSSGShaderParticleMaterialKeyProperties::OffsetVisitor()'.
    #  Naming it makes this a value class: Python owns every C++
    #  QSSGShaderParticleMaterialKeyProperties::OffsetVisitor behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN39QSSGShaderParticleMaterialKeyProperties13OffsetVisitorD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QSSGShaderParticleMaterialKeyProperties::OffsetVisitor, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    m_offset = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_offset.GET
    def _getM_offset(self) -> int:
      """
      Reads Qt's data member 'quint32
      QSSGShaderParticleMaterialKeyProperties::OffsetVisitor::m_offset'.
      """
      #  reads the data member quint32
      #      QSSGShaderParticleMaterialKeyProperties::OffsetVisitor::m_offset
      return self.uglySide.call(
          'ritual_get_39QSSGShaderParticleMaterialKeyProperties13OffsetVisi'
          'tor8m_offset',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_offset.SET
    def _setM_offset(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QSSGShaderParticleMaterialKeyProperties::OffsetVisitor::m_offset'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('m_offset', value, int)
      #  writes the data member quint32
      #      QSSGShaderParticleMaterialKeyProperties::OffsetVisitor::m_offset
      self.uglySide.call(
          'ritual_set_39QSSGShaderParticleMaterialKeyProperties13OffsetVisi'
          'tor8m_offset',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> OffsetVisitor:
      """
      Gives a new QSSGShaderParticleMaterialKeyProperties::OffsetVisitor made
      by Qt's copy constructor: a C++
      QSSGShaderParticleMaterialKeyProperties::OffsetVisitor of its own,
      which Python owns, holding what this one holds.
      """
      return QSSGShaderParticleMaterialKeyProperties.OffsetVisitor(self)

    def __deepcopy__(self, memo: dict) -> OffsetVisitor:
      """As '__copy__': C++ copies a QSSGShaderParticleMaterialKeyProperties::OffsetVisitor whole."""
      return QSSGShaderParticleMaterialKeyProperties.OffsetVisitor(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGShaderParticleMaterialKeyProperties::OffsetVisitor::OffsetVisitor(
      )', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgshaderparticlematerialkeyproperties-offsetvisitor.html
      """
      #  QSSGShaderParticleMaterialKeyProperties::OffsetVisitor::
      #      OffsetVisitor()
      self._noteCreation(
          QSSGShaderParticleMaterialKeyProperties.OffsetVisitor,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN39QSSGShaderParticleMaterialKeyProperties13OffsetVi'
              'sitorC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSSGShaderParticleMaterialKeyProperties.OffsetVisitor,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSSGShaderParticleMaterialKeyProperties::OffsetVisitor::OffsetVisitor(
      const QSSGShaderParticleMaterialKeyProperties::OffsetVisitor &other)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgshaderparticlematerialkeyproperties-offsetvisitor.html

      Parameters
      ----------

      other : QSSGShaderParticleMaterialKeyProperties.OffsetVisitor
        Passed on as a value: Qt reads the C++
        QSSGShaderParticleMaterialKeyProperties::OffsetVisitor, which stays
        Python's own.
      """
      #  QSSGShaderParticleMaterialKeyProperties::OffsetVisitor::
      #      OffsetVisitor(const
      #      QSSGShaderParticleMaterialKeyProperties::OffsetVisitor &other)
      self._noteCreation(
          QSSGShaderParticleMaterialKeyProperties.OffsetVisitor,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN39QSSGShaderParticleMaterialKeyProperties13OffsetVi'
              'sitorC1ERKS0_',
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

    @staticmethod
    def visit(*__, **_) -> Never:
      """
      Qt's 'QSSGShaderParticleMaterialKeyProperties::OffsetVisitor::visit': a
      template: a pattern and no single function.
      """
      raise NotImplementedError(
          "'QSSGShaderParticleMaterialKeyProperties.OffsetVisitor.visit' "
          "has no cute function yet. Qt's "
          "'QSSGShaderParticleMaterialKeyProperties::OffsetVisitor::visit': "
          "a template: a pattern and no single function.")

  class StringSizeVisitor(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor: a plain
    Python object standing in front of one C++
    QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor.

    C++ hands a QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor
    around as a copy, so every C++
    QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's
    QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor that Python
    can read are attributes, 1 in all: 'size'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor::
      ~StringSizeVisitor()': the destructor: Python removes its C++
      QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor by it, and
      has no other use for it.

    What has no ritual
    ------------------

    1 of the 4 functions Qt declares: 1 a template.

    What to expect
    --------------

    - The C++ QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor is
      created at the first use, not by
      'QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor back gives a
      copy the ritual made for Python, in a new cute
      QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor.
    - Each name of Qt's
      QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor that has no
      cute function yet, 'visit', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor'

    #  Qt's '~QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor()'.
    #  Naming it makes this a value class: Python owns every C++
    #  QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN39QSSGShaderParticleMaterialKeyProperties17StringSizeVisitorD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    size = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @size.GET
    def _getSize(self) -> int:
      """
      Reads Qt's data member 'qsizetype
      QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor::size'.
      """
      #  reads the data member qsizetype
      #      QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor::size
      return self.uglySide.call(
          'ritual_get_39QSSGShaderParticleMaterialKeyProperties17StringSize'
          'Visitor4size',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @size.SET
    def _setSize(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype
      QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor::size'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('size', value, int)
      #  writes the data member qsizetype
      #      QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor::size
      self.uglySide.call(
          'ritual_set_39QSSGShaderParticleMaterialKeyProperties17StringSize'
          'Visitor4size',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> StringSizeVisitor:
      """
      Gives a new QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor
      made by Qt's copy constructor: a C++
      QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor of its own,
      which Python owns, holding what this one holds.
      """
      return QSSGShaderParticleMaterialKeyProperties.StringSizeVisitor(self)

    def __deepcopy__(self, memo: dict) -> StringSizeVisitor:
      """As '__copy__': C++ copies a QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor whole."""
      return QSSGShaderParticleMaterialKeyProperties.StringSizeVisitor(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor::
      StringSizeVisitor()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgshaderparticlematerialkeyproperties-stringsizevisitor.html
      """
      #  QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor::
      #      StringSizeVisitor()
      self._noteCreation(
          QSSGShaderParticleMaterialKeyProperties.StringSizeVisitor,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN39QSSGShaderParticleMaterialKeyProperties17StringSi'
              'zeVisitorC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSSGShaderParticleMaterialKeyProperties.StringSizeVisitor,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor::
      StringSizeVisitor(const
      QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor &other)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgshaderparticlematerialkeyproperties-stringsizevisitor.html

      Parameters
      ----------

      other : QSSGShaderParticleMaterialKeyProperties.StringSizeVisitor
        Passed on as a value: Qt reads the C++
        QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor, which
        stays Python's own.
      """
      #  QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor::
      #      StringSizeVisitor(const
      #      QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor
      #      &other)
      self._noteCreation(
          QSSGShaderParticleMaterialKeyProperties.StringSizeVisitor,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN39QSSGShaderParticleMaterialKeyProperties17StringSi'
              'zeVisitorC1ERKS0_',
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

    @staticmethod
    def visit(*__, **_) -> Never:
      """
      Qt's
      'QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor::visit': a
      template: a pattern and no single function.
      """
      raise NotImplementedError(
          "'QSSGShaderParticleMaterialKeyProperties.StringSizeVisitor.visit'"
          " has no cute function yet. Qt's "
          "'QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor::visi"
          "t': a template: a pattern and no single function.")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGShaderParticleMaterialKeyProperties'

  #  Qt's '~QSSGShaderParticleMaterialKeyProperties()'. Naming it makes this
  #  a value class: Python owns every C++
  #  QSSGShaderParticleMaterialKeyProperties behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN39QSSGShaderParticleMaterialKeyPropertiesD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGShaderParticleMaterialKeyProperties, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_stringBufferSizeHint = Field()
  m_isSpriteLinear = Field()
  m_isColorTableLinear = Field()
  m_hasLighting = Field()
  m_isLineParticle = Field()
  m_isMapped = Field()
  m_isAnimated = Field()
  m_oitMSAA = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_stringBufferSizeHint.GET
  def _getM_stringBufferSizeHint(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    QSSGShaderParticleMaterialKeyProperties::m_stringBufferSizeHint'.
    """
    #  reads the data member qsizetype
    #      QSSGShaderParticleMaterialKeyProperties::m_stringBufferSizeHint
    return self.uglySide.call(
        'ritual_get_39QSSGShaderParticleMaterialKeyProperties22m_stringBuff'
        'erSizeHint',
    )

  @m_isSpriteLinear.GET
  def _getM_isSpriteLinear(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderParticleMaterialKeyProperties::m_isSpriteLinear' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSSGShaderParticleMaterialKeyProperties. It keeps this
    object alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderParticleMaterialKeyProperties::m_isSpriteLinear
    address = self.uglySide.call(
        'ritual_get_39QSSGShaderParticleMaterialKeyProperties16m_isSpriteLi'
        'near',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_isColorTableLinear.GET
  def _getM_isColorTableLinear(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderParticleMaterialKeyProperties::m_isColorTableLinear' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGShaderParticleMaterialKeyProperties. It keeps this
    object alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderParticleMaterialKeyProperties::m_isColorTableLinear
    address = self.uglySide.call(
        'ritual_get_39QSSGShaderParticleMaterialKeyProperties20m_isColorTab'
        'leLinear',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_hasLighting.GET
  def _getM_hasLighting(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderParticleMaterialKeyProperties::m_hasLighting' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGShaderParticleMaterialKeyProperties. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderParticleMaterialKeyProperties::m_hasLighting
    address = self.uglySide.call(
        'ritual_get_39QSSGShaderParticleMaterialKeyProperties13m_hasLightin'
        'g',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_isLineParticle.GET
  def _getM_isLineParticle(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderParticleMaterialKeyProperties::m_isLineParticle' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSSGShaderParticleMaterialKeyProperties. It keeps this
    object alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderParticleMaterialKeyProperties::m_isLineParticle
    address = self.uglySide.call(
        'ritual_get_39QSSGShaderParticleMaterialKeyProperties16m_isLinePart'
        'icle',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_isMapped.GET
  def _getM_isMapped(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderParticleMaterialKeyProperties::m_isMapped' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGShaderParticleMaterialKeyProperties. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderParticleMaterialKeyProperties::m_isMapped
    address = self.uglySide.call(
        'ritual_get_39QSSGShaderParticleMaterialKeyProperties10m_isMapped',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_isAnimated.GET
  def _getM_isAnimated(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderParticleMaterialKeyProperties::m_isAnimated' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGShaderParticleMaterialKeyProperties. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderParticleMaterialKeyProperties::m_isAnimated
    address = self.uglySide.call(
        'ritual_get_39QSSGShaderParticleMaterialKeyProperties12m_isAnimated',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_oitMSAA.GET
  def _getM_oitMSAA(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderParticleMaterialKeyProperties::m_oitMSAA' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGShaderParticleMaterialKeyProperties. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderParticleMaterialKeyProperties::m_oitMSAA
    address = self.uglySide.call(
        'ritual_get_39QSSGShaderParticleMaterialKeyProperties9m_oitMSAA',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_stringBufferSizeHint.SET
  def _setM_stringBufferSizeHint(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    QSSGShaderParticleMaterialKeyProperties::m_stringBufferSizeHint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_stringBufferSizeHint', value, int)
    #  writes the data member qsizetype
    #      QSSGShaderParticleMaterialKeyProperties::m_stringBufferSizeHint
    self.uglySide.call(
        'ritual_set_39QSSGShaderParticleMaterialKeyProperties22m_stringBuff'
        'erSizeHint',
        value,
    )

  @m_isSpriteLinear.SET
  def _setM_isSpriteLinear(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderParticleMaterialKeyProperties::m_isSpriteLinear'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException('m_isSpriteLinear', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderParticleMaterialKeyProperties::m_isSpriteLinear
    self.uglySide.call(
        'ritual_set_39QSSGShaderParticleMaterialKeyProperties16m_isSpriteLi'
        'near',
        self._valueOf(value),
    )

  @m_isColorTableLinear.SET
  def _setM_isColorTableLinear(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderParticleMaterialKeyProperties::m_isColorTableLinear'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException(
          'm_isColorTableLinear', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderParticleMaterialKeyProperties::m_isColorTableLinear
    self.uglySide.call(
        'ritual_set_39QSSGShaderParticleMaterialKeyProperties20m_isColorTab'
        'leLinear',
        self._valueOf(value),
    )

  @m_hasLighting.SET
  def _setM_hasLighting(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderParticleMaterialKeyProperties::m_hasLighting'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException('m_hasLighting', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderParticleMaterialKeyProperties::m_hasLighting
    self.uglySide.call(
        'ritual_set_39QSSGShaderParticleMaterialKeyProperties13m_hasLightin'
        'g',
        self._valueOf(value),
    )

  @m_isLineParticle.SET
  def _setM_isLineParticle(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderParticleMaterialKeyProperties::m_isLineParticle'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException('m_isLineParticle', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderParticleMaterialKeyProperties::m_isLineParticle
    self.uglySide.call(
        'ritual_set_39QSSGShaderParticleMaterialKeyProperties16m_isLinePart'
        'icle',
        self._valueOf(value),
    )

  @m_isMapped.SET
  def _setM_isMapped(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderParticleMaterialKeyProperties::m_isMapped'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException('m_isMapped', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderParticleMaterialKeyProperties::m_isMapped
    self.uglySide.call(
        'ritual_set_39QSSGShaderParticleMaterialKeyProperties10m_isMapped',
        self._valueOf(value),
    )

  @m_isAnimated.SET
  def _setM_isAnimated(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderParticleMaterialKeyProperties::m_isAnimated'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException('m_isAnimated', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderParticleMaterialKeyProperties::m_isAnimated
    self.uglySide.call(
        'ritual_set_39QSSGShaderParticleMaterialKeyProperties12m_isAnimated',
        self._valueOf(value),
    )

  @m_oitMSAA.SET
  def _setM_oitMSAA(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderParticleMaterialKeyProperties::m_oitMSAA'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException('m_oitMSAA', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderParticleMaterialKeyProperties::m_oitMSAA
    self.uglySide.call(
        'ritual_set_39QSSGShaderParticleMaterialKeyProperties9m_oitMSAA',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGShaderParticleMaterialKeyProperties:
    """
    Gives a new QSSGShaderParticleMaterialKeyProperties made by Qt's copy
    constructor: a C++ QSSGShaderParticleMaterialKeyProperties of its own,
    which Python owns, holding what this one holds.
    """
    return QSSGShaderParticleMaterialKeyProperties(self)

  def __deepcopy__(self, memo: dict) -> QSSGShaderParticleMaterialKeyProperties:
    """As '__copy__': C++ copies a QSSGShaderParticleMaterialKeyProperties whole."""
    return QSSGShaderParticleMaterialKeyProperties(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGShaderParticleMaterialKeyProperties::
    QSSGShaderParticleMaterialKeyProperties()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderparticlematerialkeyproperties.html
    """
    #  QSSGShaderParticleMaterialKeyProperties::
    #      QSSGShaderParticleMaterialKeyProperties()
    self._noteCreation(
        QSSGShaderParticleMaterialKeyProperties, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN39QSSGShaderParticleMaterialKeyPropertiesC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QSSGShaderParticleMaterialKeyProperties) -> None:
    """
    Notes what was given, for Qt's 'QSSGShaderParticleMaterialKeyProperties::
    QSSGShaderParticleMaterialKeyProperties(const
    QSSGShaderParticleMaterialKeyProperties &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderparticlematerialkeyproperties.html

    Parameters
    ----------

    other : QSSGShaderParticleMaterialKeyProperties
      Passed on as a value: Qt reads the C++
      QSSGShaderParticleMaterialKeyProperties, which stays Python's own.
    """
    #  QSSGShaderParticleMaterialKeyProperties::
    #      QSSGShaderParticleMaterialKeyProperties(const
    #      QSSGShaderParticleMaterialKeyProperties &other)
    self._noteCreation(
        QSSGShaderParticleMaterialKeyProperties, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN39QSSGShaderParticleMaterialKeyPropertiesC1ERKS_',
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

  def init(self) -> None:
    """
    Calls Qt's 'void QSSGShaderParticleMaterialKeyProperties::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderparticlematerialkeyproperties.html#init
    """
    #  void QSSGShaderParticleMaterialKeyProperties::init()
    self.uglySide.call(
        'ritual_ZN39QSSGShaderParticleMaterialKeyProperties4initEv',
    )

  @staticmethod
  def visitProperties(*__, **_) -> Never:
    """
    Qt's 'QSSGShaderParticleMaterialKeyProperties::visitProperties': a
    template: a pattern and no single function.
    """
    raise NotImplementedError(
        "'QSSGShaderParticleMaterialKeyProperties.visitProperties' has no "
        "cute function yet. Qt's "
        "'QSSGShaderParticleMaterialKeyProperties::visitProperties': a "
        "template: a pattern and no single function.")
