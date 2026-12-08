"""
QSGGuiThreadShaderEffectManager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgadaptationlayer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGGuiThreadShaderEffectManager to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGGuiThreadShaderEffectManager(QObject):
  """
  The cute side of Qt's QSGGuiThreadShaderEffectManager: a plain Python
  object standing in front of one C++ QSGGuiThreadShaderEffectManager.

  It is built on the cute 'QObject', as Qt's QSGGuiThreadShaderEffectManager
  is built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGGuiThreadShaderEffectManager that has a ritual
  and that Python can call so far, 6 names in all: 'metaObject', 'tr',
  'hasSeparateSamplerAndTextureObjects', 'log', 'status',
  'logAndStatusChanged'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QSGGuiThreadShaderEffectManager::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int QSGGuiThreadShaderEffectManager::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's
    'QSGGuiThreadShaderEffectManager::~QSGGuiThreadShaderEffectManager()':
    the destructor: Python never removes a C++
    QSGGuiThreadShaderEffectManager.
  - Qt's 'void
    QSGGuiThreadShaderEffectManager::prepareShaderCode(ShaderInfo::Type
    typeHint, const QUrl &src, ShaderInfo *result)': names the enum
    'QSGGuiThreadShaderEffectManager::ShaderInfo::Type', whose class cannot
    be named here.
  - Qt's 'void QSGGuiThreadShaderEffectManager::shaderCodePrepared(bool ok,
    ShaderInfo::Type typeHint, const QUrl &src, ShaderInfo *result)': names
    the enum 'QSGGuiThreadShaderEffectManager::ShaderInfo::Type', whose class
    cannot be named here.

  What has no ritual
  ------------------

  2 of the 14 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QSGGuiThreadShaderEffectManager is created at the first use, not
    by 'QSGGuiThreadShaderEffectManager(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGGuiThreadShaderEffectManager.
  - Qt tells when it has removed the C++ QSGGuiThreadShaderEffectManager.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QSGGuiThreadShaderEffectManager that has no cute
    function yet, 'prepareShaderCode', 'shaderCodePrepared', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QSGGuiThreadShaderEffectManager, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class Status(CuteNum):
    """
    The enum 'QSGGuiThreadShaderEffectManager::Status' of Qt, with the 3
    names Qt gives in it.
    """

    Compiled = Kee[int](0)
    Uncompiled = Kee[int](1)
    Error = Kee[int](2)

  #  The classes Qt writes inside QSGGuiThreadShaderEffectManager, each a
  #  class in here as in C++.

  class ShaderInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGGuiThreadShaderEffectManager::ShaderInfo: a
    plain Python object standing in front of one C++
    QSGGuiThreadShaderEffectManager::ShaderInfo.

    C++ hands a QSGGuiThreadShaderEffectManager::ShaderInfo around as a copy,
    so every C++ QSGGuiThreadShaderEffectManager::ShaderInfo behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSGGuiThreadShaderEffectManager::ShaderInfo yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QSGGuiThreadShaderEffectManager::ShaderInfo that Python can read are
    attributes, 4 in all: 'name', 'rhiShader', 'type', 'variables'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGGuiThreadShaderEffectManager::ShaderInfo::~ShaderInfo()': the
      destructor: Python removes its C++
      QSGGuiThreadShaderEffectManager::ShaderInfo by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QSGGuiThreadShaderEffectManager::ShaderInfo is created at the
      first use, not by 'QSGGuiThreadShaderEffectManager::ShaderInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGGuiThreadShaderEffectManager::ShaderInfo back
      gives a copy the ritual made for Python, in a new cute
      QSGGuiThreadShaderEffectManager::ShaderInfo.
    """

    #  The enums Qt writes inside
    #  QSGGuiThreadShaderEffectManager::ShaderInfo, each a class in here as
    #  in C++, and the names Qt has for the combinations of its flags enums.

    class Type(CuteNum):
      """
      The enum 'QSGGuiThreadShaderEffectManager::ShaderInfo::Type' of Qt,
      with the 3 names Qt gives in it.
      """

      TypeVertex = Kee[int](0)
      TypeFragment = Kee[int](1)
      TypeOther = Kee[int](2)

    class VariableType(CuteNum):
      """
      The enum 'QSGGuiThreadShaderEffectManager::ShaderInfo::VariableType' of
      Qt, with the 3 names Qt gives in it.
      """

      Constant = Kee[int](0)
      Sampler = Kee[int](1)
      Texture = Kee[int](2)

    #  The classes Qt writes inside
    #  QSGGuiThreadShaderEffectManager::ShaderInfo, each a class in here as
    #  in C++.

    class Variable(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's
      QSGGuiThreadShaderEffectManager::ShaderInfo::Variable: a plain Python
      object standing in front of one C++
      QSGGuiThreadShaderEffectManager::ShaderInfo::Variable.

      C++ hands a QSGGuiThreadShaderEffectManager::ShaderInfo::Variable
      around as a copy, so every C++
      QSGGuiThreadShaderEffectManager::ShaderInfo::Variable behind a cute one
      is Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      No function of Qt's
      QSGGuiThreadShaderEffectManager::ShaderInfo::Variable yet. It can be
      made from Python, in 2 ways; see '__init__'. The data members of Qt's
      QSGGuiThreadShaderEffectManager::ShaderInfo::Variable that Python can
      read are attributes, 4 in all: 'name', 'offset', 'size', 'bindPoint';
      see the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's
        'QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::~Variable()':
        the destructor: Python removes its C++
        QSGGuiThreadShaderEffectManager::ShaderInfo::Variable by it, and has
        no other use for it.
      - Qt's 'reads the data member VariableType
        QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::type': gives
        the enum 'QSGGuiThreadShaderEffectManager::ShaderInfo::VariableType',
        whose class cannot be named here.

      What to expect
      --------------

      - The C++ QSGGuiThreadShaderEffectManager::ShaderInfo::Variable is
        created at the first use, not by
        'QSGGuiThreadShaderEffectManager::ShaderInfo::Variable(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a
        QSGGuiThreadShaderEffectManager::ShaderInfo::Variable back gives a
        copy the ritual made for Python, in a new cute
        QSGGuiThreadShaderEffectManager::ShaderInfo::Variable.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QSGGuiThreadShaderEffectManager::ShaderInfo::Variable'

      #  Qt's '~QSGGuiThreadShaderEffectManager::ShaderInfo::Variable()'.
      #  Naming it makes this a value class: Python owns every C++
      #  QSGGuiThreadShaderEffectManager::ShaderInfo::Variable behind a cute
      #  one, and removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN31QSGGuiThreadShaderEffectManager10ShaderInfo8VariableD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  QSGGuiThreadShaderEffectManager::ShaderInfo::Variable, each read and
      #  written by rituals of its own. A member that is a value of a class
      #  is read in place: what reading it gives stands for the member
      #  itself, so a change made through it changes this object, as in C++.
      #  One that cannot be changed has no function writing it, and writing
      #  it is refused.
      name = Field()
      offset = Field()
      size = Field()
      bindPoint = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @name.GET
      def _getName(self) -> QByteArray:
        """
        Reads Qt's data member 'QByteArray
        QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::name' in
        place: what it gives stands for the member itself, and a change made
        through it changes this
        QSGGuiThreadShaderEffectManager::ShaderInfo::Variable. It keeps this
        object alive while it is held.
        """
        #  reads the data member QByteArray
        #      QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::name
        address = self.uglySide.call(
            'ritual_get_31QSGGuiThreadShaderEffectManager10ShaderInfo8Varia'
            'ble4name',
        )
        from ..QtCore import QByteArray
        return QByteArray._cuteInside(address, self)

      @offset.GET
      def _getOffset(self) -> int:
        """
        Reads Qt's data member 'uint
        QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::offset'.
        """
        #  reads the data member uint
        #      QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::offset
        return self.uglySide.call(
            'ritual_get_31QSGGuiThreadShaderEffectManager10ShaderInfo8Varia'
            'ble6offset',
        )

      @size.GET
      def _getSize(self) -> int:
        """
        Reads Qt's data member 'uint
        QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::size'.
        """
        #  reads the data member uint
        #      QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::size
        return self.uglySide.call(
            'ritual_get_31QSGGuiThreadShaderEffectManager10ShaderInfo8Varia'
            'ble4size',
        )

      @bindPoint.GET
      def _getBindPoint(self) -> int:
        """
        Reads Qt's data member 'int
        QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::bindPoint'.
        """
        #  reads the data member int
        #      QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::
        #      bindPoint
        return self.uglySide.call(
            'ritual_get_31QSGGuiThreadShaderEffectManager10ShaderInfo8Varia'
            'ble9bindPoint',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @name.SET
      def _setName(self, value: QByteArray) -> None:
        """
        Writes Qt's data member 'QByteArray
        QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::name'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        from ..QtCore import QByteArray
        if not isinstance(value, QByteArray):
          raise TypeException('name', value, QByteArray)
        #  writes the data member QByteArray
        #      QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::name
        self.uglySide.call(
            'ritual_set_31QSGGuiThreadShaderEffectManager10ShaderInfo8Varia'
            'ble4name',
            self._valueOf(value),
        )

      @offset.SET
      def _setOffset(self, value: int) -> None:
        """
        Writes Qt's data member 'uint
        QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::offset'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('offset', value, int)
        #  writes the data member uint
        #      QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::offset
        self.uglySide.call(
            'ritual_set_31QSGGuiThreadShaderEffectManager10ShaderInfo8Varia'
            'ble6offset',
            value,
        )

      @size.SET
      def _setSize(self, value: int) -> None:
        """
        Writes Qt's data member 'uint
        QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::size'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('size', value, int)
        #  writes the data member uint
        #      QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::size
        self.uglySide.call(
            'ritual_set_31QSGGuiThreadShaderEffectManager10ShaderInfo8Varia'
            'ble4size',
            value,
        )

      @bindPoint.SET
      def _setBindPoint(self, value: int) -> None:
        """
        Writes Qt's data member 'int
        QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::bindPoint'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('bindPoint', value, int)
        #  writes the data member int
        #      QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::
        #      bindPoint
        self.uglySide.call(
            'ritual_set_31QSGGuiThreadShaderEffectManager10ShaderInfo8Varia'
            'ble9bindPoint',
            value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> Variable:
        """
        Gives a new QSGGuiThreadShaderEffectManager::ShaderInfo::Variable
        made by Qt's copy constructor: a C++
        QSGGuiThreadShaderEffectManager::ShaderInfo::Variable of its own,
        which Python owns, holding what this one holds.
        """
        return QSGGuiThreadShaderEffectManager.ShaderInfo.Variable(self)

      def __deepcopy__(self, memo: dict) -> Variable:
        """As '__copy__': C++ copies a QSGGuiThreadShaderEffectManager::ShaderInfo::Variable whole."""
        return QSGGuiThreadShaderEffectManager.ShaderInfo.Variable(self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::Variable()',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qsgguithreadshadereffectmanager-shaderinfo-variable.html
        """
        #  QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::Variable()
        self._noteCreation(
            QSGGuiThreadShaderEffectManager.ShaderInfo.Variable,
            lambda: Rituals.callFrom(
                'QtQuick',
                'ritual_ZN31QSGGuiThreadShaderEffectManager10ShaderInfo8Var'
                'iableC1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QSGGuiThreadShaderEffectManager.ShaderInfo.Variable,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::Variable(
        const QSGGuiThreadShaderEffectManager::ShaderInfo::Variable &other)',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qsgguithreadshadereffectmanager-shaderinfo-variable.html

        Parameters
        ----------

        other : QSGGuiThreadShaderEffectManager.ShaderInfo.Variable
          Passed on as a value: Qt reads the C++
          QSGGuiThreadShaderEffectManager::ShaderInfo::Variable, which stays
          Python's own.
        """
        #  QSGGuiThreadShaderEffectManager::ShaderInfo::Variable::
        #      Variable(const
        #      QSGGuiThreadShaderEffectManager::ShaderInfo::Variable &other)
        self._noteCreation(
            QSGGuiThreadShaderEffectManager.ShaderInfo.Variable,
            lambda: Rituals.callFrom(
                'QtQuick',
                'ritual_ZN31QSGGuiThreadShaderEffectManager10ShaderInfo8Var'
                'iableC1ERKS1_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Qt's 'QList<QSGGuiThreadShaderEffectManager::ShaderInfo::Variable>':
    #  the list of QSGGuiThreadShaderEffectManager::ShaderInfo::Variable,
    #  which 'QList[Variable]' gives. It is made here, so that there is one
    #  as soon as there can be a
    #  QSGGuiThreadShaderEffectManager::ShaderInfo::Variable.
    QList.createSpecialization(
        Variable, 'value',
        make='ritual_list_make_QSGGuiThreadShaderEffectManager__ShaderInfo__Variable',
        add='ritual_list_add_QSGGuiThreadShaderEffectManager__ShaderInfo__Variable',
        size='ritual_list_size_QSGGuiThreadShaderEffectManager__ShaderInfo__Variable',
        at='ritual_list_at_QSGGuiThreadShaderEffectManager__ShaderInfo__Variable',
        drop='ritual_list_drop_QSGGuiThreadShaderEffectManager__ShaderInfo__Variable',
    )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGGuiThreadShaderEffectManager::ShaderInfo'

    #  Qt's '~QSGGuiThreadShaderEffectManager::ShaderInfo()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QSGGuiThreadShaderEffectManager::ShaderInfo behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN31QSGGuiThreadShaderEffectManager10ShaderInfoD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGGuiThreadShaderEffectManager::ShaderInfo,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    name = Field()
    rhiShader = Field()
    type = Field()
    variables = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString
      QSGGuiThreadShaderEffectManager::ShaderInfo::name'.
      """
      #  reads the data member QString
      #      QSGGuiThreadShaderEffectManager::ShaderInfo::name
      return self.uglySide.call(
          'ritual_get_31QSGGuiThreadShaderEffectManager10ShaderInfo4name',
      )

    @rhiShader.GET
    def _getRhiShader(self) -> QShader:
      """
      Reads Qt's data member 'QShader
      QSGGuiThreadShaderEffectManager::ShaderInfo::rhiShader' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QSGGuiThreadShaderEffectManager::ShaderInfo. It keeps this
      object alive while it is held.
      """
      #  reads the data member QShader
      #      QSGGuiThreadShaderEffectManager::ShaderInfo::rhiShader
      address = self.uglySide.call(
          'ritual_get_31QSGGuiThreadShaderEffectManager10ShaderInfo9rhiShad'
          'er',
      )
      from ..QtGui import QShader
      return QShader._cuteInside(address, self)

    @type.GET
    def _getType(self) -> Type:
      """
      Reads Qt's data member
      'QSGGuiThreadShaderEffectManager::ShaderInfo::Type
      QSGGuiThreadShaderEffectManager::ShaderInfo::type'.
      """
      #  reads the data member Type
      #      QSGGuiThreadShaderEffectManager::ShaderInfo::type
      return QSGGuiThreadShaderEffectManager.ShaderInfo.Type(
          self.uglySide.call(
              'ritual_get_31QSGGuiThreadShaderEffectManager10ShaderInfo4typ'
              'e',
          ))

    @variables.GET
    def _getVariables(self) -> QList[Variable]:
      """
      Reads Qt's data member
      'QList<QSGGuiThreadShaderEffectManager::ShaderInfo::Variable>
      QSGGuiThreadShaderEffectManager::ShaderInfo::variables' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QSGGuiThreadShaderEffectManager::ShaderInfo. It keeps this
      object alive while it is held.
      """
      #  reads the data member QList<Variable>
      #      QSGGuiThreadShaderEffectManager::ShaderInfo::variables
      address = self.uglySide.call(
          'ritual_get_31QSGGuiThreadShaderEffectManager10ShaderInfo9variabl'
          'es',
      )
      return QList[QSGGuiThreadShaderEffectManager.ShaderInfo.Variable]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QSGGuiThreadShaderEffectManager::ShaderInfo::name'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString
      #      QSGGuiThreadShaderEffectManager::ShaderInfo::name
      self.uglySide.call(
          'ritual_set_31QSGGuiThreadShaderEffectManager10ShaderInfo4name',
          value,
      )

    @rhiShader.SET
    def _setRhiShader(self, value: QShader) -> None:
      """
      Writes Qt's data member 'QShader
      QSGGuiThreadShaderEffectManager::ShaderInfo::rhiShader'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QShader
      if not isinstance(value, QShader):
        raise TypeException('rhiShader', value, QShader)
      #  writes the data member QShader
      #      QSGGuiThreadShaderEffectManager::ShaderInfo::rhiShader
      self.uglySide.call(
          'ritual_set_31QSGGuiThreadShaderEffectManager10ShaderInfo9rhiShad'
          'er',
          self._valueOf(value),
      )

    @type.SET
    def _setType(self, value: Type) -> None:
      """
      Writes Qt's data member
      'QSGGuiThreadShaderEffectManager::ShaderInfo::Type
      QSGGuiThreadShaderEffectManager::ShaderInfo::type'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSGGuiThreadShaderEffectManager.ShaderInfo.Type):
        raise TypeException(
            'type', value, QSGGuiThreadShaderEffectManager.ShaderInfo.Type)
      #  writes the data member Type
      #      QSGGuiThreadShaderEffectManager::ShaderInfo::type
      self.uglySide.call(
          'ritual_set_31QSGGuiThreadShaderEffectManager10ShaderInfo4type',
          value.value,
      )

    @variables.SET
    def _setVariables(self, value: QList[Variable]) -> None:
      """
      Writes Qt's data member
      'QList<QSGGuiThreadShaderEffectManager::ShaderInfo::Variable>
      QSGGuiThreadShaderEffectManager::ShaderInfo::variables'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[QSGGuiThreadShaderEffectManager.ShaderInfo.Variable](value)
      if not isinstance(value, QList[QSGGuiThreadShaderEffectManager.ShaderInfo.Variable]):
        raise TypeException(
            'variables', value, QList[QSGGuiThreadShaderEffectManager.ShaderInfo.Variable])
      #  writes the data member QList<Variable>
      #      QSGGuiThreadShaderEffectManager::ShaderInfo::variables
      self.uglySide.call(
          'ritual_set_31QSGGuiThreadShaderEffectManager10ShaderInfo9variabl'
          'es',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ShaderInfo:
      """
      Gives a new QSGGuiThreadShaderEffectManager::ShaderInfo made by Qt's
      copy constructor: a C++ QSGGuiThreadShaderEffectManager::ShaderInfo of
      its own, which Python owns, holding what this one holds.
      """
      return QSGGuiThreadShaderEffectManager.ShaderInfo(self)

    def __deepcopy__(self, memo: dict) -> ShaderInfo:
      """As '__copy__': C++ copies a QSGGuiThreadShaderEffectManager::ShaderInfo whole."""
      return QSGGuiThreadShaderEffectManager.ShaderInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGGuiThreadShaderEffectManager::ShaderInfo::ShaderInfo()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgguithreadshadereffectmanager-shaderinfo.html
      """
      #  QSGGuiThreadShaderEffectManager::ShaderInfo::ShaderInfo()
      self._noteCreation(
          QSGGuiThreadShaderEffectManager.ShaderInfo,
          lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN31QSGGuiThreadShaderEffectManager10ShaderInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSGGuiThreadShaderEffectManager.ShaderInfo,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSGGuiThreadShaderEffectManager::ShaderInfo::ShaderInfo(const
      QSGGuiThreadShaderEffectManager::ShaderInfo &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgguithreadshadereffectmanager-shaderinfo.html

      Parameters
      ----------

      other : QSGGuiThreadShaderEffectManager.ShaderInfo
        Passed on as a value: Qt reads the C++
        QSGGuiThreadShaderEffectManager::ShaderInfo, which stays Python's
        own.
      """
      #  QSGGuiThreadShaderEffectManager::ShaderInfo::ShaderInfo(const
      #      QSGGuiThreadShaderEffectManager::ShaderInfo &other)
      self._noteCreation(
          QSGGuiThreadShaderEffectManager.ShaderInfo,
          lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN31QSGGuiThreadShaderEffectManager10ShaderInfoC1ERKS'
              '0_',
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
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QSGGuiThreadShaderEffectManager::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgguithreadshadereffectmanager.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSGGuiThreadShaderEffectManager::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN31QSGGuiThreadShaderEffectManager2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGGuiThreadShaderEffectManager'
  #  The signals Qt declares in QSGGuiThreadShaderEffectManager, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('shaderCodePrepared', 'logAndStatusChanged')

  #  A C++ QSGGuiThreadShaderEffectManager Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGGuiThreadShaderEffectManager'

  #  The functions Qt calls itself that QSGGuiThreadShaderEffectManager is
  #  the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'hasSeparateSamplerAndTextureObjects': (
          ('_ZNK31QSGGuiThreadShaderEffectManager35hasSeparateSamplerAndTex'
           'tureObjectsEv',
           ('bool', 'number', ''),
           ()),
      ),
      'log': (
          ('_ZNK31QSGGuiThreadShaderEffectManager3logEv',
           ('address', 'text', ''),
           ()),
      ),
      'status': (
          ('_ZNK31QSGGuiThreadShaderEffectManager6statusEv',
           ('int', 'enum', 'QtQuick:QSGGuiThreadShaderEffectManager.Status'),
           ()),
      ),
      'prepareShaderCode': (
          ('_ZN31QSGGuiThreadShaderEffectManager17prepareShaderCodeENS_10Sh'
           'aderInfo4TypeERK4QUrlPS0_',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum',
                'QtQuick:QSGGuiThreadShaderEffectManager.ShaderInfo.Type'),
               ('address', 'value', 'QtCore:QUrl'),
               ('address', 'address',
                'QtQuick:QSGGuiThreadShaderEffectManager.ShaderInfo'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QSGGuiThreadShaderEffectManager::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgguithreadshadereffectmanager.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QSGGuiThreadShaderEffectManager::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK31QSGGuiThreadShaderEffectManager10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @abstract
  def hasSeparateSamplerAndTextureObjects(self) -> bool:
    """
    Qt's 'bool
    QSGGuiThreadShaderEffectManager::hasSeparateSamplerAndTextureObjects()
    const', an abstract method: a class built on
    QSGGuiThreadShaderEffectManager writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgguithreadshadereffectmanager.html
    """

  @abstract
  def log(self) -> str:
    """
    Qt's 'QString QSGGuiThreadShaderEffectManager::log() const', an abstract
    method: a class built on QSGGuiThreadShaderEffectManager writes it, and
    Qt calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgguithreadshadereffectmanager.html#log

    Returns
    -------

    str
      The text Qt gave back.
    """

  @abstract
  def status(self) -> Status:
    """
    Qt's 'Status QSGGuiThreadShaderEffectManager::status() const', an
    abstract method: a class built on QSGGuiThreadShaderEffectManager writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgguithreadshadereffectmanager.html#status

    Returns
    -------

    Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Status(number)' gives.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSGGuiThreadShaderEffectManager::QSGGuiThreadShaderEffectManager()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgguithreadshadereffectmanager.html
    """
    #  QSGGuiThreadShaderEffectManager::QSGGuiThreadShaderEffectManager()
    self._noteCreation(
        QSGGuiThreadShaderEffectManager, lambda: Rituals.callFrom(
            'QtQuick', 'ritual_ZN31QSGGuiThreadShaderEffectManagerC1Ev',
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

  def logAndStatusChanged(self) -> None:
    """
    Calls Qt's 'void QSGGuiThreadShaderEffectManager::logAndStatusChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgguithreadshadereffectmanager.html
    """
    #  void QSGGuiThreadShaderEffectManager::logAndStatusChanged()
    self.uglySide.call(
        'ritual_ZN31QSGGuiThreadShaderEffectManager19logAndStatusChangedEv',
    )

  @staticmethod
  def prepareShaderCode(*__, **_) -> Never:
    """
    Qt's 'void
    QSGGuiThreadShaderEffectManager::prepareShaderCode(ShaderInfo::Type
    typeHint, const QUrl &src, ShaderInfo *result)': names the enum
    'QSGGuiThreadShaderEffectManager::ShaderInfo::Type', whose class cannot
    be named here.
    """
    raise NotImplementedError(
        "'QSGGuiThreadShaderEffectManager.prepareShaderCode' has no cute "
        "function yet. Qt's 'void "
        "QSGGuiThreadShaderEffectManager::prepareShaderCode(ShaderInfo::Type"
        " typeHint, const QUrl &src, ShaderInfo *result)': names the enum "
        "'QSGGuiThreadShaderEffectManager::ShaderInfo::Type', whose class "
        "cannot be named here.")

  @staticmethod
  def shaderCodePrepared(*__, **_) -> Never:
    """
    Qt's 'void QSGGuiThreadShaderEffectManager::shaderCodePrepared(bool ok,
    ShaderInfo::Type typeHint, const QUrl &src, ShaderInfo *result)': names
    the enum 'QSGGuiThreadShaderEffectManager::ShaderInfo::Type', whose class
    cannot be named here.
    """
    raise NotImplementedError(
        "'QSGGuiThreadShaderEffectManager.shaderCodePrepared' has no cute "
        "function yet. Qt's 'void "
        "QSGGuiThreadShaderEffectManager::shaderCodePrepared(bool ok, "
        "ShaderInfo::Type typeHint, const QUrl &src, ShaderInfo *result)': "
        "names the enum "
        "'QSGGuiThreadShaderEffectManager::ShaderInfo::Type', whose class "
        "cannot be named here.")
