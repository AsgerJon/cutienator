"""
QSSGShaderResourceMergeContext binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgshaderresourcemergecontext_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGShaderResourceMergeContext to be private: it declares the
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
from ..QtCore import QHash
from . import QSSGShaderGeneratorStage, QSSGShaderGeneratorStageFlags
from . import QSSGRenderShaderMetadata

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QSSGShaderResourceMergeContext(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGShaderResourceMergeContext: a plain Python object
  standing in front of one C++ QSSGShaderResourceMergeContext.

  C++ hands a QSSGShaderResourceMergeContext around as a copy, so every C++
  QSSGShaderResourceMergeContext behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QSSGShaderResourceMergeContext that has a ritual and
  that Python can call so far, 5 names in all: 'registerInput',
  'registerOutput', 'registerSampler', 'registerImage',
  'registerUniformMember'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QSSGShaderResourceMergeContext that
  Python can read are attributes, 5 in all: 'm_nextFreeResourceBinding',
  'm_nextFreeImageBinding', 'm_nextFreeInLocation', 'm_nextFreeOutLocation',
  'viewCount'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGShaderResourceMergeContext::~QSSGShaderResourceMergeContext()':
    the destructor: Python removes its C++ QSSGShaderResourceMergeContext by
    it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 10 functions Qt declares: 3 leans on
  'QSSGShaderResourceMergeContext.

  What to expect
  --------------

  - The C++ QSSGShaderResourceMergeContext is created at the first use, not
    by 'QSSGShaderResourceMergeContext(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGShaderResourceMergeContext back gives a copy the
    ritual made for Python, in a new cute QSSGShaderResourceMergeContext.
  - Each name of Qt's QSSGShaderResourceMergeContext that has no cute
    function yet, 'rearrangeResources', 'setAdditionalBufferAmount', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QSSGShaderResourceMergeContext, each a
  #  class in here as in C++.

  class BlockMember(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGShaderResourceMergeContext::BlockMember: a
    plain Python object standing in front of one C++
    QSSGShaderResourceMergeContext::BlockMember.

    C++ hands a QSSGShaderResourceMergeContext::BlockMember around as a copy,
    so every C++ QSSGShaderResourceMergeContext::BlockMember behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGShaderResourceMergeContext::BlockMember yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QSSGShaderResourceMergeContext::BlockMember that Python can read are
    attributes, 4 in all: 'type', 'name', 'conditionType', 'conditionName';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGShaderResourceMergeContext::BlockMember::~BlockMember()': the
      destructor: Python removes its C++
      QSSGShaderResourceMergeContext::BlockMember by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QSSGShaderResourceMergeContext::BlockMember is created at the
      first use, not by 'QSSGShaderResourceMergeContext::BlockMember(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGShaderResourceMergeContext::BlockMember back
      gives a copy the ritual made for Python, in a new cute
      QSSGShaderResourceMergeContext::BlockMember.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGShaderResourceMergeContext::BlockMember'

    #  Qt's '~QSSGShaderResourceMergeContext::BlockMember()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QSSGShaderResourceMergeContext::BlockMember behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN30QSSGShaderResourceMergeContext11BlockMemberD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGShaderResourceMergeContext::BlockMember,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    type = Field()
    name = Field()
    conditionType = Field()
    conditionName = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.GET
    def _getType(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QSSGShaderResourceMergeContext::BlockMember::type' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSSGShaderResourceMergeContext::BlockMember. It keeps this
      object alive while it is held.
      """
      #  reads the data member QByteArray
      #      QSSGShaderResourceMergeContext::BlockMember::type
      address = self.uglySide.call(
          'ritual_get_30QSSGShaderResourceMergeContext11BlockMember4type',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @name.GET
    def _getName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QSSGShaderResourceMergeContext::BlockMember::name' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSSGShaderResourceMergeContext::BlockMember. It keeps this
      object alive while it is held.
      """
      #  reads the data member QByteArray
      #      QSSGShaderResourceMergeContext::BlockMember::name
      address = self.uglySide.call(
          'ritual_get_30QSSGShaderResourceMergeContext11BlockMember4name',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @conditionType.GET
    def _getConditionType(
        self,
    ) -> QSSGRenderShaderMetadata.Uniform.Condition:
      """
      Reads Qt's data member 'QSSGRenderShaderMetadata::Uniform::Condition
      QSSGShaderResourceMergeContext::BlockMember::conditionType'.
      """
      #  reads the data member QSSGRenderShaderMetadata::Uniform::Condition
      #      QSSGShaderResourceMergeContext::BlockMember::conditionType
      return QSSGRenderShaderMetadata.Uniform.Condition(self.uglySide.call(
          'ritual_get_30QSSGShaderResourceMergeContext11BlockMember13condit'
          'ionType',
      ))

    @conditionName.GET
    def _getConditionName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QSSGShaderResourceMergeContext::BlockMember::conditionName' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QSSGShaderResourceMergeContext::BlockMember. It keeps
      this object alive while it is held.
      """
      #  reads the data member QByteArray
      #      QSSGShaderResourceMergeContext::BlockMember::conditionName
      address = self.uglySide.call(
          'ritual_get_30QSSGShaderResourceMergeContext11BlockMember13condit'
          'ionName',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.SET
    def _setType(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QSSGShaderResourceMergeContext::BlockMember::type'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('type', value, QByteArray)
      #  writes the data member QByteArray
      #      QSSGShaderResourceMergeContext::BlockMember::type
      self.uglySide.call(
          'ritual_set_30QSSGShaderResourceMergeContext11BlockMember4type',
          self._valueOf(value),
      )

    @name.SET
    def _setName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QSSGShaderResourceMergeContext::BlockMember::name'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('name', value, QByteArray)
      #  writes the data member QByteArray
      #      QSSGShaderResourceMergeContext::BlockMember::name
      self.uglySide.call(
          'ritual_set_30QSSGShaderResourceMergeContext11BlockMember4name',
          self._valueOf(value),
      )

    @conditionType.SET
    def _setConditionType(
        self,
        value: QSSGRenderShaderMetadata.Uniform.Condition,
    ) -> None:
      """
      Writes Qt's data member 'QSSGRenderShaderMetadata::Uniform::Condition
      QSSGShaderResourceMergeContext::BlockMember::conditionType'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSSGRenderShaderMetadata.Uniform.Condition):
        raise TypeException(
            'conditionType', value, QSSGRenderShaderMetadata.Uniform.Condition)
      #  writes the data member QSSGRenderShaderMetadata::Uniform::Condition
      #      QSSGShaderResourceMergeContext::BlockMember::conditionType
      self.uglySide.call(
          'ritual_set_30QSSGShaderResourceMergeContext11BlockMember13condit'
          'ionType',
          value.value,
      )

    @conditionName.SET
    def _setConditionName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QSSGShaderResourceMergeContext::BlockMember::conditionName'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('conditionName', value, QByteArray)
      #  writes the data member QByteArray
      #      QSSGShaderResourceMergeContext::BlockMember::conditionName
      self.uglySide.call(
          'ritual_set_30QSSGShaderResourceMergeContext11BlockMember13condit'
          'ionName',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> BlockMember:
      """
      Gives a new QSSGShaderResourceMergeContext::BlockMember made by Qt's
      copy constructor: a C++ QSSGShaderResourceMergeContext::BlockMember of
      its own, which Python owns, holding what this one holds.
      """
      return QSSGShaderResourceMergeContext.BlockMember(self)

    def __deepcopy__(self, memo: dict) -> BlockMember:
      """As '__copy__': C++ copies a QSSGShaderResourceMergeContext::BlockMember whole."""
      return QSSGShaderResourceMergeContext.BlockMember(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGShaderResourceMergeContext::BlockMember::BlockMember()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgshaderresourcemergecontext-blockmember.html
      """
      #  QSSGShaderResourceMergeContext::BlockMember::BlockMember()
      self._noteCreation(
          QSSGShaderResourceMergeContext.BlockMember,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN30QSSGShaderResourceMergeContext11BlockMemberC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSSGShaderResourceMergeContext.BlockMember,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSSGShaderResourceMergeContext::BlockMember::BlockMember(const
      QSSGShaderResourceMergeContext::BlockMember &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgshaderresourcemergecontext-blockmember.html

      Parameters
      ----------

      other : QSSGShaderResourceMergeContext.BlockMember
        Passed on as a value: Qt reads the C++
        QSSGShaderResourceMergeContext::BlockMember, which stays Python's
        own.
      """
      #  QSSGShaderResourceMergeContext::BlockMember::BlockMember(const
      #      QSSGShaderResourceMergeContext::BlockMember &other)
      self._noteCreation(
          QSSGShaderResourceMergeContext.BlockMember,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN30QSSGShaderResourceMergeContext11BlockMemberC1ERKS'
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

  class Image(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGShaderResourceMergeContext::Image: a plain
    Python object standing in front of one C++
    QSSGShaderResourceMergeContext::Image.

    C++ hands a QSSGShaderResourceMergeContext::Image around as a copy, so
    every C++ QSSGShaderResourceMergeContext::Image behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGShaderResourceMergeContext::Image yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGShaderResourceMergeContext::Image that Python can read are
    attributes, 2 in all: 'imgType', 'qualifiers'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGShaderResourceMergeContext::Image::~Image()': the destructor:
      Python removes its C++ QSSGShaderResourceMergeContext::Image by it, and
      has no other use for it.

    What to expect
    --------------

    - The C++ QSSGShaderResourceMergeContext::Image is created at the first
      use, not by 'QSSGShaderResourceMergeContext::Image(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGShaderResourceMergeContext::Image back gives a
      copy the ritual made for Python, in a new cute
      QSSGShaderResourceMergeContext::Image.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGShaderResourceMergeContext::Image'

    #  Qt's '~QSSGShaderResourceMergeContext::Image()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QSSGShaderResourceMergeContext::Image behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN30QSSGShaderResourceMergeContext5ImageD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGShaderResourceMergeContext::Image, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    imgType = Field()
    qualifiers = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @imgType.GET
    def _getImgType(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QSSGShaderResourceMergeContext::Image::imgType' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSSGShaderResourceMergeContext::Image. It keeps this object alive while
      it is held.
      """
      #  reads the data member QByteArray
      #      QSSGShaderResourceMergeContext::Image::imgType
      address = self.uglySide.call(
          'ritual_get_30QSSGShaderResourceMergeContext5Image7imgType',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @qualifiers.GET
    def _getQualifiers(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QSSGShaderResourceMergeContext::Image::qualifiers' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSSGShaderResourceMergeContext::Image. It keeps this
      object alive while it is held.
      """
      #  reads the data member QByteArray
      #      QSSGShaderResourceMergeContext::Image::qualifiers
      address = self.uglySide.call(
          'ritual_get_30QSSGShaderResourceMergeContext5Image10qualifiers',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @imgType.SET
    def _setImgType(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QSSGShaderResourceMergeContext::Image::imgType'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('imgType', value, QByteArray)
      #  writes the data member QByteArray
      #      QSSGShaderResourceMergeContext::Image::imgType
      self.uglySide.call(
          'ritual_set_30QSSGShaderResourceMergeContext5Image7imgType',
          self._valueOf(value),
      )

    @qualifiers.SET
    def _setQualifiers(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QSSGShaderResourceMergeContext::Image::qualifiers'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('qualifiers', value, QByteArray)
      #  writes the data member QByteArray
      #      QSSGShaderResourceMergeContext::Image::qualifiers
      self.uglySide.call(
          'ritual_set_30QSSGShaderResourceMergeContext5Image10qualifiers',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Image:
      """
      Gives a new QSSGShaderResourceMergeContext::Image made by Qt's copy
      constructor: a C++ QSSGShaderResourceMergeContext::Image of its own,
      which Python owns, holding what this one holds.
      """
      return QSSGShaderResourceMergeContext.Image(self)

    def __deepcopy__(self, memo: dict) -> Image:
      """As '__copy__': C++ copies a QSSGShaderResourceMergeContext::Image whole."""
      return QSSGShaderResourceMergeContext.Image(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGShaderResourceMergeContext::Image::Image()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgshaderresourcemergecontext-image.html#Image
      """
      #  QSSGShaderResourceMergeContext::Image::Image()
      self._noteCreation(
          QSSGShaderResourceMergeContext.Image, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN30QSSGShaderResourceMergeContext5ImageC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSSGShaderResourceMergeContext.Image) -> None:
      """
      Notes what was given, for Qt's
      'QSSGShaderResourceMergeContext::Image::Image(const
      QSSGShaderResourceMergeContext::Image &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgshaderresourcemergecontext-image.html#Image

      Parameters
      ----------

      other : QSSGShaderResourceMergeContext.Image
        Passed on as a value: Qt reads the C++
        QSSGShaderResourceMergeContext::Image, which stays Python's own.
      """
      #  QSSGShaderResourceMergeContext::Image::Image(const
      #      QSSGShaderResourceMergeContext::Image &other)
      self._noteCreation(
          QSSGShaderResourceMergeContext.Image, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN30QSSGShaderResourceMergeContext5ImageC1ERKS0_',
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

  class InOutVar(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGShaderResourceMergeContext::InOutVar: a plain
    Python object standing in front of one C++
    QSSGShaderResourceMergeContext::InOutVar.

    C++ hands a QSSGShaderResourceMergeContext::InOutVar around as a copy, so
    every C++ QSSGShaderResourceMergeContext::InOutVar behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGShaderResourceMergeContext::InOutVar yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGShaderResourceMergeContext::InOutVar that Python can read are
    attributes, 7 in all: 'stageOutputFrom', 'stagesInputIn', 'type', 'name',
    'location', 'output', 'flat'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGShaderResourceMergeContext::InOutVar::~InOutVar()': the
      destructor: Python removes its C++
      QSSGShaderResourceMergeContext::InOutVar by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QSSGShaderResourceMergeContext::InOutVar is created at the
      first use, not by 'QSSGShaderResourceMergeContext::InOutVar(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGShaderResourceMergeContext::InOutVar back gives
      a copy the ritual made for Python, in a new cute
      QSSGShaderResourceMergeContext::InOutVar.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGShaderResourceMergeContext::InOutVar'

    #  Qt's '~QSSGShaderResourceMergeContext::InOutVar()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QSSGShaderResourceMergeContext::InOutVar behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN30QSSGShaderResourceMergeContext8InOutVarD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGShaderResourceMergeContext::InOutVar,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    stageOutputFrom = Field()
    stagesInputIn = Field()
    type = Field()
    name = Field()
    location = Field()
    output = Field()
    flat = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @stageOutputFrom.GET
    def _getStageOutputFrom(self) -> QSSGShaderGeneratorStageFlags:
      """
      Reads Qt's data member 'QSSGShaderGeneratorStageFlags
      QSSGShaderResourceMergeContext::InOutVar::stageOutputFrom'.
      """
      #  reads the data member QSSGShaderGeneratorStageFlags
      #      QSSGShaderResourceMergeContext::InOutVar::stageOutputFrom
      return QSSGShaderGeneratorStageFlags(self.uglySide.call(
          'ritual_get_30QSSGShaderResourceMergeContext8InOutVar15stageOutpu'
          'tFrom',
      ))

    @stagesInputIn.GET
    def _getStagesInputIn(self) -> QSSGShaderGeneratorStageFlags:
      """
      Reads Qt's data member 'QSSGShaderGeneratorStageFlags
      QSSGShaderResourceMergeContext::InOutVar::stagesInputIn'.
      """
      #  reads the data member QSSGShaderGeneratorStageFlags
      #      QSSGShaderResourceMergeContext::InOutVar::stagesInputIn
      return QSSGShaderGeneratorStageFlags(self.uglySide.call(
          'ritual_get_30QSSGShaderResourceMergeContext8InOutVar13stagesInpu'
          'tIn',
      ))

    @type.GET
    def _getType(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QSSGShaderResourceMergeContext::InOutVar::type' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSSGShaderResourceMergeContext::InOutVar. It keeps this object alive
      while it is held.
      """
      #  reads the data member QByteArray
      #      QSSGShaderResourceMergeContext::InOutVar::type
      address = self.uglySide.call(
          'ritual_get_30QSSGShaderResourceMergeContext8InOutVar4type',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @name.GET
    def _getName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QSSGShaderResourceMergeContext::InOutVar::name' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSSGShaderResourceMergeContext::InOutVar. It keeps this object alive
      while it is held.
      """
      #  reads the data member QByteArray
      #      QSSGShaderResourceMergeContext::InOutVar::name
      address = self.uglySide.call(
          'ritual_get_30QSSGShaderResourceMergeContext8InOutVar4name',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @location.GET
    def _getLocation(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGShaderResourceMergeContext::InOutVar::location'.
      """
      #  reads the data member int
      #      QSSGShaderResourceMergeContext::InOutVar::location
      return self.uglySide.call(
          'ritual_get_30QSSGShaderResourceMergeContext8InOutVar8location',
      )

    @output.GET
    def _getOutput(self) -> bool:
      """
      Reads Qt's data member 'bool
      QSSGShaderResourceMergeContext::InOutVar::output'.
      """
      #  reads the data member bool
      #      QSSGShaderResourceMergeContext::InOutVar::output
      return self.uglySide.call(
          'ritual_get_30QSSGShaderResourceMergeContext8InOutVar6output',
      )

    @flat.GET
    def _getFlat(self) -> bool:
      """
      Reads Qt's data member 'bool
      QSSGShaderResourceMergeContext::InOutVar::flat'.
      """
      #  reads the data member bool
      #      QSSGShaderResourceMergeContext::InOutVar::flat
      return self.uglySide.call(
          'ritual_get_30QSSGShaderResourceMergeContext8InOutVar4flat',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @stageOutputFrom.SET
    def _setStageOutputFrom(
        self,
        value: QSSGShaderGeneratorStageFlags,
    ) -> None:
      """
      Writes Qt's data member 'QSSGShaderGeneratorStageFlags
      QSSGShaderResourceMergeContext::InOutVar::stageOutputFrom'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSSGShaderGeneratorStageFlags):
        raise TypeException(
            'stageOutputFrom', value, QSSGShaderGeneratorStageFlags)
      #  writes the data member QSSGShaderGeneratorStageFlags
      #      QSSGShaderResourceMergeContext::InOutVar::stageOutputFrom
      self.uglySide.call(
          'ritual_set_30QSSGShaderResourceMergeContext8InOutVar15stageOutpu'
          'tFrom',
          value.value,
      )

    @stagesInputIn.SET
    def _setStagesInputIn(
        self,
        value: QSSGShaderGeneratorStageFlags,
    ) -> None:
      """
      Writes Qt's data member 'QSSGShaderGeneratorStageFlags
      QSSGShaderResourceMergeContext::InOutVar::stagesInputIn'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSSGShaderGeneratorStageFlags):
        raise TypeException(
            'stagesInputIn', value, QSSGShaderGeneratorStageFlags)
      #  writes the data member QSSGShaderGeneratorStageFlags
      #      QSSGShaderResourceMergeContext::InOutVar::stagesInputIn
      self.uglySide.call(
          'ritual_set_30QSSGShaderResourceMergeContext8InOutVar13stagesInpu'
          'tIn',
          value.value,
      )

    @type.SET
    def _setType(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QSSGShaderResourceMergeContext::InOutVar::type'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('type', value, QByteArray)
      #  writes the data member QByteArray
      #      QSSGShaderResourceMergeContext::InOutVar::type
      self.uglySide.call(
          'ritual_set_30QSSGShaderResourceMergeContext8InOutVar4type',
          self._valueOf(value),
      )

    @name.SET
    def _setName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QSSGShaderResourceMergeContext::InOutVar::name'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('name', value, QByteArray)
      #  writes the data member QByteArray
      #      QSSGShaderResourceMergeContext::InOutVar::name
      self.uglySide.call(
          'ritual_set_30QSSGShaderResourceMergeContext8InOutVar4name',
          self._valueOf(value),
      )

    @location.SET
    def _setLocation(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGShaderResourceMergeContext::InOutVar::location'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('location', value, int)
      #  writes the data member int
      #      QSSGShaderResourceMergeContext::InOutVar::location
      self.uglySide.call(
          'ritual_set_30QSSGShaderResourceMergeContext8InOutVar8location',
          value,
      )

    @output.SET
    def _setOutput(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QSSGShaderResourceMergeContext::InOutVar::output'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('output', value, bool)
      #  writes the data member bool
      #      QSSGShaderResourceMergeContext::InOutVar::output
      self.uglySide.call(
          'ritual_set_30QSSGShaderResourceMergeContext8InOutVar6output',
          value,
      )

    @flat.SET
    def _setFlat(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QSSGShaderResourceMergeContext::InOutVar::flat'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('flat', value, bool)
      #  writes the data member bool
      #      QSSGShaderResourceMergeContext::InOutVar::flat
      self.uglySide.call(
          'ritual_set_30QSSGShaderResourceMergeContext8InOutVar4flat', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> InOutVar:
      """
      Gives a new QSSGShaderResourceMergeContext::InOutVar made by Qt's copy
      constructor: a C++ QSSGShaderResourceMergeContext::InOutVar of its own,
      which Python owns, holding what this one holds.
      """
      return QSSGShaderResourceMergeContext.InOutVar(self)

    def __deepcopy__(self, memo: dict) -> InOutVar:
      """As '__copy__': C++ copies a QSSGShaderResourceMergeContext::InOutVar whole."""
      return QSSGShaderResourceMergeContext.InOutVar(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGShaderResourceMergeContext::InOutVar::InOutVar()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgshaderresourcemergecontext-inoutvar.html
      """
      #  QSSGShaderResourceMergeContext::InOutVar::InOutVar()
      self._noteCreation(
          QSSGShaderResourceMergeContext.InOutVar, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN30QSSGShaderResourceMergeContext8InOutVarC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSSGShaderResourceMergeContext.InOutVar,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSSGShaderResourceMergeContext::InOutVar::InOutVar(const
      QSSGShaderResourceMergeContext::InOutVar &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgshaderresourcemergecontext-inoutvar.html

      Parameters
      ----------

      other : QSSGShaderResourceMergeContext.InOutVar
        Passed on as a value: Qt reads the C++
        QSSGShaderResourceMergeContext::InOutVar, which stays Python's own.
      """
      #  QSSGShaderResourceMergeContext::InOutVar::InOutVar(const
      #      QSSGShaderResourceMergeContext::InOutVar &other)
      self._noteCreation(
          QSSGShaderResourceMergeContext.InOutVar, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN30QSSGShaderResourceMergeContext8InOutVarC1ERKS0_',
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

  class Sampler(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGShaderResourceMergeContext::Sampler: a plain
    Python object standing in front of one C++
    QSSGShaderResourceMergeContext::Sampler.

    C++ hands a QSSGShaderResourceMergeContext::Sampler around as a copy, so
    every C++ QSSGShaderResourceMergeContext::Sampler behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGShaderResourceMergeContext::Sampler yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGShaderResourceMergeContext::Sampler that Python can read are
    attributes, 5 in all: 'type', 'name', 'conditionType', 'conditionName',
    'binding'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGShaderResourceMergeContext::Sampler::~Sampler()': the
      destructor: Python removes its C++
      QSSGShaderResourceMergeContext::Sampler by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QSSGShaderResourceMergeContext::Sampler is created at the first
      use, not by 'QSSGShaderResourceMergeContext::Sampler(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGShaderResourceMergeContext::Sampler back gives
      a copy the ritual made for Python, in a new cute
      QSSGShaderResourceMergeContext::Sampler.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGShaderResourceMergeContext::Sampler'

    #  Qt's '~QSSGShaderResourceMergeContext::Sampler()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QSSGShaderResourceMergeContext::Sampler behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN30QSSGShaderResourceMergeContext7SamplerD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGShaderResourceMergeContext::Sampler, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    type = Field()
    name = Field()
    conditionType = Field()
    conditionName = Field()
    binding = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.GET
    def _getType(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QSSGShaderResourceMergeContext::Sampler::type' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSSGShaderResourceMergeContext::Sampler. It keeps this object alive
      while it is held.
      """
      #  reads the data member QByteArray
      #      QSSGShaderResourceMergeContext::Sampler::type
      address = self.uglySide.call(
          'ritual_get_30QSSGShaderResourceMergeContext7Sampler4type',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @name.GET
    def _getName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QSSGShaderResourceMergeContext::Sampler::name' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSSGShaderResourceMergeContext::Sampler. It keeps this object alive
      while it is held.
      """
      #  reads the data member QByteArray
      #      QSSGShaderResourceMergeContext::Sampler::name
      address = self.uglySide.call(
          'ritual_get_30QSSGShaderResourceMergeContext7Sampler4name',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @conditionType.GET
    def _getConditionType(
        self,
    ) -> QSSGRenderShaderMetadata.Uniform.Condition:
      """
      Reads Qt's data member 'QSSGRenderShaderMetadata::Uniform::Condition
      QSSGShaderResourceMergeContext::Sampler::conditionType'.
      """
      #  reads the data member QSSGRenderShaderMetadata::Uniform::Condition
      #      QSSGShaderResourceMergeContext::Sampler::conditionType
      return QSSGRenderShaderMetadata.Uniform.Condition(self.uglySide.call(
          'ritual_get_30QSSGShaderResourceMergeContext7Sampler13conditionTy'
          'pe',
      ))

    @conditionName.GET
    def _getConditionName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QSSGShaderResourceMergeContext::Sampler::conditionName' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QSSGShaderResourceMergeContext::Sampler. It keeps this
      object alive while it is held.
      """
      #  reads the data member QByteArray
      #      QSSGShaderResourceMergeContext::Sampler::conditionName
      address = self.uglySide.call(
          'ritual_get_30QSSGShaderResourceMergeContext7Sampler13conditionNa'
          'me',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @binding.GET
    def _getBinding(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGShaderResourceMergeContext::Sampler::binding'.
      """
      #  reads the data member int
      #      QSSGShaderResourceMergeContext::Sampler::binding
      return self.uglySide.call(
          'ritual_get_30QSSGShaderResourceMergeContext7Sampler7binding',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.SET
    def _setType(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QSSGShaderResourceMergeContext::Sampler::type'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('type', value, QByteArray)
      #  writes the data member QByteArray
      #      QSSGShaderResourceMergeContext::Sampler::type
      self.uglySide.call(
          'ritual_set_30QSSGShaderResourceMergeContext7Sampler4type',
          self._valueOf(value),
      )

    @name.SET
    def _setName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QSSGShaderResourceMergeContext::Sampler::name'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('name', value, QByteArray)
      #  writes the data member QByteArray
      #      QSSGShaderResourceMergeContext::Sampler::name
      self.uglySide.call(
          'ritual_set_30QSSGShaderResourceMergeContext7Sampler4name',
          self._valueOf(value),
      )

    @conditionType.SET
    def _setConditionType(
        self,
        value: QSSGRenderShaderMetadata.Uniform.Condition,
    ) -> None:
      """
      Writes Qt's data member 'QSSGRenderShaderMetadata::Uniform::Condition
      QSSGShaderResourceMergeContext::Sampler::conditionType'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSSGRenderShaderMetadata.Uniform.Condition):
        raise TypeException(
            'conditionType', value, QSSGRenderShaderMetadata.Uniform.Condition)
      #  writes the data member QSSGRenderShaderMetadata::Uniform::Condition
      #      QSSGShaderResourceMergeContext::Sampler::conditionType
      self.uglySide.call(
          'ritual_set_30QSSGShaderResourceMergeContext7Sampler13conditionTy'
          'pe',
          value.value,
      )

    @conditionName.SET
    def _setConditionName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QSSGShaderResourceMergeContext::Sampler::conditionName'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('conditionName', value, QByteArray)
      #  writes the data member QByteArray
      #      QSSGShaderResourceMergeContext::Sampler::conditionName
      self.uglySide.call(
          'ritual_set_30QSSGShaderResourceMergeContext7Sampler13conditionNa'
          'me',
          self._valueOf(value),
      )

    @binding.SET
    def _setBinding(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGShaderResourceMergeContext::Sampler::binding'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('binding', value, int)
      #  writes the data member int
      #      QSSGShaderResourceMergeContext::Sampler::binding
      self.uglySide.call(
          'ritual_set_30QSSGShaderResourceMergeContext7Sampler7binding',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Sampler:
      """
      Gives a new QSSGShaderResourceMergeContext::Sampler made by Qt's copy
      constructor: a C++ QSSGShaderResourceMergeContext::Sampler of its own,
      which Python owns, holding what this one holds.
      """
      return QSSGShaderResourceMergeContext.Sampler(self)

    def __deepcopy__(self, memo: dict) -> Sampler:
      """As '__copy__': C++ copies a QSSGShaderResourceMergeContext::Sampler whole."""
      return QSSGShaderResourceMergeContext.Sampler(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGShaderResourceMergeContext::Sampler::Sampler()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgshaderresourcemergecontext-sampler.html
      """
      #  QSSGShaderResourceMergeContext::Sampler::Sampler()
      self._noteCreation(
          QSSGShaderResourceMergeContext.Sampler, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN30QSSGShaderResourceMergeContext7SamplerC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSSGShaderResourceMergeContext.Sampler,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSSGShaderResourceMergeContext::Sampler::Sampler(const
      QSSGShaderResourceMergeContext::Sampler &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgshaderresourcemergecontext-sampler.html

      Parameters
      ----------

      other : QSSGShaderResourceMergeContext.Sampler
        Passed on as a value: Qt reads the C++
        QSSGShaderResourceMergeContext::Sampler, which stays Python's own.
      """
      #  QSSGShaderResourceMergeContext::Sampler::Sampler(const
      #      QSSGShaderResourceMergeContext::Sampler &other)
      self._noteCreation(
          QSSGShaderResourceMergeContext.Sampler, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN30QSSGShaderResourceMergeContext7SamplerC1ERKS0_',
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
  __qt_class__ = 'QSSGShaderResourceMergeContext'

  #  Qt's '~QSSGShaderResourceMergeContext()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGShaderResourceMergeContext behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN30QSSGShaderResourceMergeContextD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGShaderResourceMergeContext, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_nextFreeResourceBinding = Field()
  m_nextFreeImageBinding = Field()
  m_nextFreeInLocation = Field()
  m_nextFreeOutLocation = Field()
  viewCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_nextFreeResourceBinding.GET
  def _getM_nextFreeResourceBinding(self) -> int:
    """
    Reads Qt's data member 'int
    QSSGShaderResourceMergeContext::m_nextFreeResourceBinding'.
    """
    #  reads the data member int
    #      QSSGShaderResourceMergeContext::m_nextFreeResourceBinding
    return self.uglySide.call(
        'ritual_get_30QSSGShaderResourceMergeContext25m_nextFreeResourceBin'
        'ding',
    )

  @m_nextFreeImageBinding.GET
  def _getM_nextFreeImageBinding(self) -> int:
    """
    Reads Qt's data member 'int
    QSSGShaderResourceMergeContext::m_nextFreeImageBinding'.
    """
    #  reads the data member int
    #      QSSGShaderResourceMergeContext::m_nextFreeImageBinding
    return self.uglySide.call(
        'ritual_get_30QSSGShaderResourceMergeContext22m_nextFreeImageBindin'
        'g',
    )

  @m_nextFreeInLocation.GET
  def _getM_nextFreeInLocation(self) -> QHash[int, int]:
    """
    Reads Qt's data member 'QHash<int, int>
    QSSGShaderResourceMergeContext::m_nextFreeInLocation' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGShaderResourceMergeContext. It keeps this object alive while it
    is held.
    """
    #  reads the data member QHash<int, int>
    #      QSSGShaderResourceMergeContext::m_nextFreeInLocation
    address = self.uglySide.call(
        'ritual_get_30QSSGShaderResourceMergeContext20m_nextFreeInLocation',
    )
    return QHash[int, int]._cuteInside(address, self)

  @m_nextFreeOutLocation.GET
  def _getM_nextFreeOutLocation(self) -> QHash[int, int]:
    """
    Reads Qt's data member 'QHash<int, int>
    QSSGShaderResourceMergeContext::m_nextFreeOutLocation' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGShaderResourceMergeContext. It keeps this object alive while it
    is held.
    """
    #  reads the data member QHash<int, int>
    #      QSSGShaderResourceMergeContext::m_nextFreeOutLocation
    address = self.uglySide.call(
        'ritual_get_30QSSGShaderResourceMergeContext21m_nextFreeOutLocation',
    )
    return QHash[int, int]._cuteInside(address, self)

  @viewCount.GET
  def _getViewCount(self) -> int:
    """
    Reads Qt's data member 'int QSSGShaderResourceMergeContext::viewCount'.
    """
    #  reads the data member int QSSGShaderResourceMergeContext::viewCount
    return self.uglySide.call(
        'ritual_get_30QSSGShaderResourceMergeContext9viewCount',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_nextFreeResourceBinding.SET
  def _setM_nextFreeResourceBinding(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSSGShaderResourceMergeContext::m_nextFreeResourceBinding'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_nextFreeResourceBinding', value, int)
    #  writes the data member int
    #      QSSGShaderResourceMergeContext::m_nextFreeResourceBinding
    self.uglySide.call(
        'ritual_set_30QSSGShaderResourceMergeContext25m_nextFreeResourceBin'
        'ding',
        value,
    )

  @m_nextFreeImageBinding.SET
  def _setM_nextFreeImageBinding(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSSGShaderResourceMergeContext::m_nextFreeImageBinding'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_nextFreeImageBinding', value, int)
    #  writes the data member int
    #      QSSGShaderResourceMergeContext::m_nextFreeImageBinding
    self.uglySide.call(
        'ritual_set_30QSSGShaderResourceMergeContext22m_nextFreeImageBindin'
        'g',
        value,
    )

  @m_nextFreeInLocation.SET
  def _setM_nextFreeInLocation(self, value: QHash[int, int]) -> None:
    """
    Writes Qt's data member 'QHash<int, int>
    QSSGShaderResourceMergeContext::m_nextFreeInLocation'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QHash[int, int](value)
    if not isinstance(value, QHash[int, int]):
      raise TypeException('m_nextFreeInLocation', value, QHash[int, int])
    #  writes the data member QHash<int, int>
    #      QSSGShaderResourceMergeContext::m_nextFreeInLocation
    self.uglySide.call(
        'ritual_set_30QSSGShaderResourceMergeContext20m_nextFreeInLocation',
        self._valueOf(value),
    )

  @m_nextFreeOutLocation.SET
  def _setM_nextFreeOutLocation(self, value: QHash[int, int]) -> None:
    """
    Writes Qt's data member 'QHash<int, int>
    QSSGShaderResourceMergeContext::m_nextFreeOutLocation'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QHash[int, int](value)
    if not isinstance(value, QHash[int, int]):
      raise TypeException('m_nextFreeOutLocation', value, QHash[int, int])
    #  writes the data member QHash<int, int>
    #      QSSGShaderResourceMergeContext::m_nextFreeOutLocation
    self.uglySide.call(
        'ritual_set_30QSSGShaderResourceMergeContext21m_nextFreeOutLocation',
        self._valueOf(value),
    )

  @viewCount.SET
  def _setViewCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGShaderResourceMergeContext::viewCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('viewCount', value, int)
    #  writes the data member int QSSGShaderResourceMergeContext::viewCount
    self.uglySide.call(
        'ritual_set_30QSSGShaderResourceMergeContext9viewCount', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGShaderResourceMergeContext:
    """
    Gives a new QSSGShaderResourceMergeContext made by Qt's copy constructor:
    a C++ QSSGShaderResourceMergeContext of its own, which Python owns,
    holding what this one holds.
    """
    return QSSGShaderResourceMergeContext(self)

  def __deepcopy__(self, memo: dict) -> QSSGShaderResourceMergeContext:
    """As '__copy__': C++ copies a QSSGShaderResourceMergeContext whole."""
    return QSSGShaderResourceMergeContext(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QSSGShaderResourceMergeContext) -> None:
    """
    Notes what was given, for Qt's
    'QSSGShaderResourceMergeContext::QSSGShaderResourceMergeContext(const
    QSSGShaderResourceMergeContext &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderresourcemergecontext.html

    Parameters
    ----------

    other : QSSGShaderResourceMergeContext
      Passed on as a value: Qt reads the C++ QSSGShaderResourceMergeContext,
      which stays Python's own.
    """
    #  QSSGShaderResourceMergeContext::QSSGShaderResourceMergeContext(const
    #      QSSGShaderResourceMergeContext &other)
    self._noteCreation(
        QSSGShaderResourceMergeContext, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN30QSSGShaderResourceMergeContextC1ERKS_',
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

  @overload(QSSGShaderGeneratorStage, QByteArray, QByteArray)
  @overload(QSSGShaderGeneratorStage, QByteArray, QByteArray, bool)
  def registerInput(
      self,
      stage: QSSGShaderGeneratorStage,
      type: QByteArray,
      name: QByteArray,
      flat: bool = False,
  ) -> None:
    """
    Calls Qt's 'void
    QSSGShaderResourceMergeContext::registerInput(QSSGShaderGeneratorStage
    stage, const QByteArray &type, const QByteArray &name, bool flat)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderresourcemergecontext.html#registerInput

    Parameters
    ----------

    stage : QSSGShaderGeneratorStage
      Passed on as its number.

    type : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    flat : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QSSGShaderResourceMergeContext::registerInput(
    #      QSSGShaderGeneratorStage stage, const QByteArray &type, const
    #      QByteArray &name, bool flat)
    self.uglySide.call(
        'ritual_ZN30QSSGShaderResourceMergeContext13registerInputE24QSSGSha'
        'derGeneratorStageRK10QByteArrayS3_b',
        stage.value, self._valueOf(type), self._valueOf(name), flat,
    )

  @overload(QSSGShaderGeneratorStage, QByteArray, QByteArray)
  @overload(QSSGShaderGeneratorStage, QByteArray, QByteArray, bool)
  def registerOutput(
      self,
      stage: QSSGShaderGeneratorStage,
      type: QByteArray,
      name: QByteArray,
      flat: bool = False,
  ) -> None:
    """
    Calls Qt's 'void
    QSSGShaderResourceMergeContext::registerOutput(QSSGShaderGeneratorStage
    stage, const QByteArray &type, const QByteArray &name, bool flat)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderresourcemergecontext.html#registerOutput

    Parameters
    ----------

    stage : QSSGShaderGeneratorStage
      Passed on as its number.

    type : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    flat : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QSSGShaderResourceMergeContext::registerOutput(
    #      QSSGShaderGeneratorStage stage, const QByteArray &type, const
    #      QByteArray &name, bool flat)
    self.uglySide.call(
        'ritual_ZN30QSSGShaderResourceMergeContext14registerOutputE24QSSGSh'
        'aderGeneratorStageRK10QByteArrayS3_b',
        stage.value, self._valueOf(type), self._valueOf(name), flat,
    )

  @overload(QByteArray, QByteArray)
  @overload(
      QByteArray, QByteArray, QSSGRenderShaderMetadata.Uniform.Condition,
  )
  @overload(
      QByteArray, QByteArray, QSSGRenderShaderMetadata.Uniform.Condition,
      QByteArray,
  )
  def registerSampler(
      self,
      type: QByteArray,
      name: QByteArray,
      conditionType: QSSGRenderShaderMetadata.Uniform.Condition = (
          QSSGRenderShaderMetadata.Uniform.Condition.NULL),
      conditionName: Optional[QByteArray] = None,
  ) -> None:
    """
    Calls Qt's 'void QSSGShaderResourceMergeContext::registerSampler(const
    QByteArray &type, const QByteArray &name,
    QSSGRenderShaderMetadata::Uniform::Condition conditionType, const
    QByteArray &conditionName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderresourcemergecontext.html

    Parameters
    ----------

    type : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    conditionType : QSSGRenderShaderMetadata.Uniform.Condition
      Passed on as its number. May be left out, as in Qt: it is then
      QSSGRenderShaderMetadata.Uniform.Condition.NULL.

    conditionName : Optional[QByteArray]
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own. May be left out, as in Qt: a new 'QByteArray()' is then passed on.
    """
    #  void QSSGShaderResourceMergeContext::registerSampler(const QByteArray
    #      &type, const QByteArray &name,
    #      QSSGRenderShaderMetadata::Uniform::Condition conditionType, const
    #      QByteArray &conditionName)
    if conditionName is None:
      from ..QtCore import QByteArray
      conditionName = QByteArray()
    self.uglySide.call(
        'ritual_ZN30QSSGShaderResourceMergeContext15registerSamplerERK10QBy'
        'teArrayS2_N24QSSGRenderShaderMetadata7Uniform9ConditionES2_',
        self._valueOf(type), self._valueOf(name), conditionType.value,
        self._valueOf(conditionName),
    )

  @overload(QByteArray, QByteArray, QByteArray, QByteArray)
  @overload(
      QByteArray, QByteArray, QByteArray, QByteArray,
      QSSGRenderShaderMetadata.Uniform.Condition,
  )
  @overload(
      QByteArray, QByteArray, QByteArray, QByteArray,
      QSSGRenderShaderMetadata.Uniform.Condition, QByteArray,
  )
  def registerImage(
      self,
      type: QByteArray,
      name: QByteArray,
      imgtype: QByteArray,
      qualifiers: QByteArray,
      conditionType: QSSGRenderShaderMetadata.Uniform.Condition = (
          QSSGRenderShaderMetadata.Uniform.Condition.NULL),
      conditionName: Optional[QByteArray] = None,
  ) -> None:
    """
    Calls Qt's 'void QSSGShaderResourceMergeContext::registerImage(const
    QByteArray &type, const QByteArray &name, const QByteArray &imgtype,
    const QByteArray &qualifiers,
    QSSGRenderShaderMetadata::Uniform::Condition conditionType, const
    QByteArray &conditionName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderresourcemergecontext.html#registerImage

    Parameters
    ----------

    type : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    imgtype : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    qualifiers : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    conditionType : QSSGRenderShaderMetadata.Uniform.Condition
      Passed on as its number. May be left out, as in Qt: it is then
      QSSGRenderShaderMetadata.Uniform.Condition.NULL.

    conditionName : Optional[QByteArray]
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own. May be left out, as in Qt: a new 'QByteArray()' is then passed on.
    """
    #  void QSSGShaderResourceMergeContext::registerImage(const QByteArray
    #      &type, const QByteArray &name, const QByteArray &imgtype, const
    #      QByteArray &qualifiers,
    #      QSSGRenderShaderMetadata::Uniform::Condition conditionType, const
    #      QByteArray &conditionName)
    if conditionName is None:
      from ..QtCore import QByteArray
      conditionName = QByteArray()
    self.uglySide.call(
        'ritual_ZN30QSSGShaderResourceMergeContext13registerImageERK10QByte'
        'ArrayS2_S2_S2_N24QSSGRenderShaderMetadata7Uniform9ConditionES2_',
        self._valueOf(type), self._valueOf(name), self._valueOf(imgtype),
        self._valueOf(qualifiers), conditionType.value,
        self._valueOf(conditionName),
    )

  @overload(QByteArray, QByteArray)
  @overload(
      QByteArray, QByteArray, QSSGRenderShaderMetadata.Uniform.Condition,
  )
  @overload(
      QByteArray, QByteArray, QSSGRenderShaderMetadata.Uniform.Condition,
      QByteArray,
  )
  def registerUniformMember(
      self,
      type: QByteArray,
      name: QByteArray,
      conditionType: QSSGRenderShaderMetadata.Uniform.Condition = (
          QSSGRenderShaderMetadata.Uniform.Condition.NULL),
      conditionName: Optional[QByteArray] = None,
  ) -> None:
    """
    Calls Qt's 'void
    QSSGShaderResourceMergeContext::registerUniformMember(const QByteArray
    &type, const QByteArray &name,
    QSSGRenderShaderMetadata::Uniform::Condition conditionType, const
    QByteArray &conditionName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderresourcemergecontext.html

    Parameters
    ----------

    type : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    conditionType : QSSGRenderShaderMetadata.Uniform.Condition
      Passed on as its number. May be left out, as in Qt: it is then
      QSSGRenderShaderMetadata.Uniform.Condition.NULL.

    conditionName : Optional[QByteArray]
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own. May be left out, as in Qt: a new 'QByteArray()' is then passed on.
    """
    #  void QSSGShaderResourceMergeContext::registerUniformMember(const
    #      QByteArray &type, const QByteArray &name,
    #      QSSGRenderShaderMetadata::Uniform::Condition conditionType, const
    #      QByteArray &conditionName)
    if conditionName is None:
      from ..QtCore import QByteArray
      conditionName = QByteArray()
    self.uglySide.call(
        'ritual_ZN30QSSGShaderResourceMergeContext21registerUniformMemberER'
        'K10QByteArrayS2_N24QSSGRenderShaderMetadata7Uniform9ConditionES2_',
        self._valueOf(type), self._valueOf(name), conditionType.value,
        self._valueOf(conditionName),
    )

  @staticmethod
  def rearrangeResources(*__, **_) -> Never:
    """
    Qt's 'void QSSGShaderResourceMergeContext::rearrangeResources()': leans
    on 'QSSGShaderResourceMergeContext::s_additionalBuffers', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QSSGShaderResourceMergeContext.rearrangeResources' has no cute "
        "function yet. Qt's 'void "
        "QSSGShaderResourceMergeContext::rearrangeResources()': leans on "
        "'QSSGShaderResourceMergeContext::s_additionalBuffers', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def setAdditionalBufferAmount(*__, **_) -> Never:
    """
    Qt's 'void QSSGShaderResourceMergeContext::setAdditionalBufferAmount(int
    amount)': leans on 'QSSGShaderResourceMergeContext::s_additionalBuffers',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QSSGShaderResourceMergeContext.setAdditionalBufferAmount' has no "
        "cute function yet. Qt's 'void "
        "QSSGShaderResourceMergeContext::setAdditionalBufferAmount(int "
        "amount)': leans on "
        "'QSSGShaderResourceMergeContext::s_additionalBuffers', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")
