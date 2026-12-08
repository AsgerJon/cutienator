"""
QRhiShaderResourceBinding binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost,
#  save 'serializeLayoutDescription', written by hand on 2026-12-06 and kept
#  by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from collections.abc import Iterable
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QRhiBuffer, QRhiSampler, QRhiTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiBuffer = WAIT['QRhiBuffer']
  QRhiSampler = WAIT['QRhiSampler']
  QRhiTexture = WAIT['QRhiTexture']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRhiShaderResourceBinding(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiShaderResourceBinding: a plain Python object
  standing in front of one C++ QRhiShaderResourceBinding.

  C++ hands a QRhiShaderResourceBinding around as a copy, so every C++
  QRhiShaderResourceBinding behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QRhiShaderResourceBinding that has a ritual and that
  Python can call so far, 15 names in all: 'isLayoutCompatible',
  'uniformBuffer', 'uniformBufferWithDynamicOffset', 'sampledTexture',
  'sampledTextures', 'texture', 'textures', 'sampler', 'imageLoad',
  'imageStore', 'imageLoadStore', 'bufferLoad', 'bufferStore',
  'bufferLoadStore', 'serializeLayoutDescription'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QRhiShaderResourceBinding that Python can read are attributes, 1 in all:
  'd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiShaderResourceBinding::~QRhiShaderResourceBinding()': the
    destructor: Python removes its C++ QRhiShaderResourceBinding by it, and
    has no other use for it.

  What has no ritual
  ------------------

  None of the 22 functions Qt declares: its 1 template,
  'serializeLayoutDescription', has a ritual written by hand.

  What to expect
  --------------

  - The C++ QRhiShaderResourceBinding is created at the first use, not by
    'QRhiShaderResourceBinding(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiShaderResourceBinding back gives a copy the
    ritual made for Python, in a new cute QRhiShaderResourceBinding.
  - Qt's template taking the type from the argument,
    'serializeLayoutDescription', is written by hand: the pair of addresses
    of C++ is one iterable of Python, and the numbers C++ writes through its
    last argument come back, as 'serializeLayoutDescription([first,
    second])'.
  """

  #  The enums Qt writes inside QRhiShaderResourceBinding, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class StageFlag(CuteFlags):
    """
    The flags enum 'QRhiShaderResourceBinding::StageFlag' of Qt, with the 6
    names Qt gives in it. Qt names the type of its combinations
    'QRhiShaderResourceBinding::StageFlags'.
    """

    VertexStage = 0x1
    TessellationControlStage = 0x2
    TessellationEvaluationStage = 0x4
    GeometryStage = 0x8
    FragmentStage = 0x10
    ComputeStage = 0x20

  StageFlags = StageFlag

  class Type(CuteNum):
    """
    The enum 'QRhiShaderResourceBinding::Type' of Qt, with the 10 names Qt
    gives in it.
    """

    UniformBuffer = Kee[int](0)
    SampledTexture = Kee[int](1)
    Texture = Kee[int](2)
    Sampler = Kee[int](3)
    ImageLoad = Kee[int](4)
    ImageStore = Kee[int](5)
    ImageLoadStore = Kee[int](6)
    BufferLoad = Kee[int](7)
    BufferStore = Kee[int](8)
    BufferLoadStore = Kee[int](9)

  #  The classes Qt writes inside QRhiShaderResourceBinding, each a class in
  #  here as in C++.

  class Data(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiShaderResourceBinding::Data: a plain Python
    object standing in front of one C++ QRhiShaderResourceBinding::Data.

    C++ hands a QRhiShaderResourceBinding::Data around as a copy, so every
    C++ QRhiShaderResourceBinding::Data behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QRhiShaderResourceBinding::Data that has a ritual
    and that Python can call so far, 1 name in all: 'arraySize'. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QRhiShaderResourceBinding::Data that Python can read are attributes, 1 in
    all: 'binding'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QRhiShaderResourceBinding::Data::~Data()': the destructor: Python
      removes its C++ QRhiShaderResourceBinding::Data by it, and has no other
      use for it.
    - Qt's 'reads the data member QRhiShaderResourceBinding::StageFlags
      QRhiShaderResourceBinding::Data::stage': gives the enum
      'QRhiShaderResourceBinding::StageFlag', whose class cannot be named
      here.
    - Qt's 'reads the data member QRhiShaderResourceBinding::Type
      QRhiShaderResourceBinding::Data::type': gives the enum
      'QRhiShaderResourceBinding::Type', whose class cannot be named here.

    What has no ritual
    ------------------

    1 of the 5 functions Qt declares: 1 a template.

    What to expect
    --------------

    - The C++ QRhiShaderResourceBinding::Data is created at the first use,
      not by 'QRhiShaderResourceBinding::Data(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRhiShaderResourceBinding::Data back gives a copy
      the ritual made for Python, in a new cute
      QRhiShaderResourceBinding::Data.
    - Each name of Qt's QRhiShaderResourceBinding::Data that has no cute
      function yet, 'serialize', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    #  The classes Qt writes inside QRhiShaderResourceBinding::Data, each a
    #  class in here as in C++.

    class StorageBufferData(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's
      QRhiShaderResourceBinding::Data::StorageBufferData: a plain Python
      object standing in front of one C++
      QRhiShaderResourceBinding::Data::StorageBufferData.

      C++ hands a QRhiShaderResourceBinding::Data::StorageBufferData around
      as a copy, so every C++
      QRhiShaderResourceBinding::Data::StorageBufferData behind a cute one is
      Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      No function of Qt's QRhiShaderResourceBinding::Data::StorageBufferData
      yet. It can be made from Python, in 2 ways; see '__init__'. The data
      members of Qt's QRhiShaderResourceBinding::Data::StorageBufferData that
      Python can read are attributes, 3 in all: 'buf', 'offset', 'maybeSize';
      see the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QRhiShaderResourceBinding::Data::StorageBufferData::
        ~StorageBufferData()': the destructor: Python removes its C++
        QRhiShaderResourceBinding::Data::StorageBufferData by it, and has no
        other use for it.

      What to expect
      --------------

      - The C++ QRhiShaderResourceBinding::Data::StorageBufferData is created
        at the first use, not by
        'QRhiShaderResourceBinding::Data::StorageBufferData(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a
        QRhiShaderResourceBinding::Data::StorageBufferData back gives a copy
        the ritual made for Python, in a new cute
        QRhiShaderResourceBinding::Data::StorageBufferData.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QRhiShaderResourceBinding::Data::StorageBufferData'

      #  Qt's '~QRhiShaderResourceBinding::Data::StorageBufferData()'. Naming
      #  it makes this a value class: Python owns every C++
      #  QRhiShaderResourceBinding::Data::StorageBufferData behind a cute
      #  one, and removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN25QRhiShaderResourceBinding4Data17StorageBufferDataD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  QRhiShaderResourceBinding::Data::StorageBufferData, each read and
      #  written by rituals of its own. A member that is a value of a class
      #  is read in place: what reading it gives stands for the member
      #  itself, so a change made through it changes this object, as in C++.
      #  One that cannot be changed has no function writing it, and writing
      #  it is refused.
      buf = Field()
      offset = Field()
      maybeSize = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @buf.GET
      def _getBuf(self) -> Optional[QRhiBuffer]:
        """
        Reads Qt's data member 'QRhiBuffer *
        QRhiShaderResourceBinding::Data::StorageBufferData::buf'.
        """
        #  reads the data member QRhiBuffer *
        #      QRhiShaderResourceBinding::Data::StorageBufferData::buf
        address = self.uglySide.call(
            'ritual_get_25QRhiShaderResourceBinding4Data17StorageBufferData'
            '3buf',
        )
        from . import QRhiBuffer
        return QRhiBuffer._cuteAt(address)

      @offset.GET
      def _getOffset(self) -> int:
        """
        Reads Qt's data member 'quint32
        QRhiShaderResourceBinding::Data::StorageBufferData::offset'.
        """
        #  reads the data member quint32
        #      QRhiShaderResourceBinding::Data::StorageBufferData::offset
        return self.uglySide.call(
            'ritual_get_25QRhiShaderResourceBinding4Data17StorageBufferData'
            '6offset',
        )

      @maybeSize.GET
      def _getMaybeSize(self) -> int:
        """
        Reads Qt's data member 'quint32
        QRhiShaderResourceBinding::Data::StorageBufferData::maybeSize'.
        """
        #  reads the data member quint32
        #      QRhiShaderResourceBinding::Data::StorageBufferData::maybeSize
        return self.uglySide.call(
            'ritual_get_25QRhiShaderResourceBinding4Data17StorageBufferData'
            '9maybeSize',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @buf.SET
      def _setBuf(self, value: QRhiBuffer) -> None:
        """
        Writes Qt's data member 'QRhiBuffer *
        QRhiShaderResourceBinding::Data::StorageBufferData::buf'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        from . import QRhiBuffer
        if not isinstance(value, (QRhiBuffer, NoneType)):
          raise TypeException('buf', value, QRhiBuffer, NoneType)
        #  writes the data member QRhiBuffer *
        #      QRhiShaderResourceBinding::Data::StorageBufferData::buf
        self.uglySide.call(
            'ritual_set_25QRhiShaderResourceBinding4Data17StorageBufferData'
            '3buf',
            self._addressOf(value),
        )

      @offset.SET
      def _setOffset(self, value: int) -> None:
        """
        Writes Qt's data member 'quint32
        QRhiShaderResourceBinding::Data::StorageBufferData::offset'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('offset', value, int)
        #  writes the data member quint32
        #      QRhiShaderResourceBinding::Data::StorageBufferData::offset
        self.uglySide.call(
            'ritual_set_25QRhiShaderResourceBinding4Data17StorageBufferData'
            '6offset',
            value,
        )

      @maybeSize.SET
      def _setMaybeSize(self, value: int) -> None:
        """
        Writes Qt's data member 'quint32
        QRhiShaderResourceBinding::Data::StorageBufferData::maybeSize'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('maybeSize', value, int)
        #  writes the data member quint32
        #      QRhiShaderResourceBinding::Data::StorageBufferData::maybeSize
        self.uglySide.call(
            'ritual_set_25QRhiShaderResourceBinding4Data17StorageBufferData'
            '9maybeSize',
            value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> StorageBufferData:
        """
        Gives a new QRhiShaderResourceBinding::Data::StorageBufferData made
        by Qt's copy constructor: a C++
        QRhiShaderResourceBinding::Data::StorageBufferData of its own, which
        Python owns, holding what this one holds.
        """
        return QRhiShaderResourceBinding.Data.StorageBufferData(self)

      def __deepcopy__(self, memo: dict) -> StorageBufferData:
        """As '__copy__': C++ copies a QRhiShaderResourceBinding::Data::StorageBufferData whole."""
        return QRhiShaderResourceBinding.Data.StorageBufferData(self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QRhiShaderResourceBinding::Data::StorageBufferData::
        StorageBufferData()', which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qrhishaderresourcebinding-data-storagebufferdata.html
        """
        #  QRhiShaderResourceBinding::Data::StorageBufferData::
        #      StorageBufferData()
        self._noteCreation(
            QRhiShaderResourceBinding.Data.StorageBufferData,
            lambda: Rituals.callFrom(
                'QtGui',
                'ritual_ZN25QRhiShaderResourceBinding4Data17StorageBufferDa'
                'taC1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QRhiShaderResourceBinding.Data.StorageBufferData,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QRhiShaderResourceBinding::Data::StorageBufferData::
        StorageBufferData(const
        QRhiShaderResourceBinding::Data::StorageBufferData &other)', which is
        called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qrhishaderresourcebinding-data-storagebufferdata.html

        Parameters
        ----------

        other : QRhiShaderResourceBinding.Data.StorageBufferData
          Passed on as a value: Qt reads the C++
          QRhiShaderResourceBinding::Data::StorageBufferData, which stays
          Python's own.
        """
        #  QRhiShaderResourceBinding::Data::StorageBufferData::
        #      StorageBufferData(const
        #      QRhiShaderResourceBinding::Data::StorageBufferData &other)
        self._noteCreation(
            QRhiShaderResourceBinding.Data.StorageBufferData,
            lambda: Rituals.callFrom(
                'QtGui',
                'ritual_ZN25QRhiShaderResourceBinding4Data17StorageBufferDa'
                'taC1ERKS1_',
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

    class StorageImageData(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's
      QRhiShaderResourceBinding::Data::StorageImageData: a plain Python
      object standing in front of one C++
      QRhiShaderResourceBinding::Data::StorageImageData.

      C++ hands a QRhiShaderResourceBinding::Data::StorageImageData around as
      a copy, so every C++ QRhiShaderResourceBinding::Data::StorageImageData
      behind a cute one is Python's own: it is removed, by the ritual named
      in '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      No function of Qt's QRhiShaderResourceBinding::Data::StorageImageData
      yet. It can be made from Python, in 2 ways; see '__init__'. The data
      members of Qt's QRhiShaderResourceBinding::Data::StorageImageData that
      Python can read are attributes, 2 in all: 'tex', 'level'; see the
      section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QRhiShaderResourceBinding::Data::StorageImageData::
        ~StorageImageData()': the destructor: Python removes its C++
        QRhiShaderResourceBinding::Data::StorageImageData by it, and has no
        other use for it.

      What to expect
      --------------

      - The C++ QRhiShaderResourceBinding::Data::StorageImageData is created
        at the first use, not by
        'QRhiShaderResourceBinding::Data::StorageImageData(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QRhiShaderResourceBinding::Data::StorageImageData
        back gives a copy the ritual made for Python, in a new cute
        QRhiShaderResourceBinding::Data::StorageImageData.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QRhiShaderResourceBinding::Data::StorageImageData'

      #  Qt's '~QRhiShaderResourceBinding::Data::StorageImageData()'. Naming
      #  it makes this a value class: Python owns every C++
      #  QRhiShaderResourceBinding::Data::StorageImageData behind a cute one,
      #  and removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN25QRhiShaderResourceBinding4Data16StorageImageDataD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  QRhiShaderResourceBinding::Data::StorageImageData, each read and
      #  written by rituals of its own. A member that is a value of a class
      #  is read in place: what reading it gives stands for the member
      #  itself, so a change made through it changes this object, as in C++.
      #  One that cannot be changed has no function writing it, and writing
      #  it is refused.
      tex = Field()
      level = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @tex.GET
      def _getTex(self) -> Optional[QRhiTexture]:
        """
        Reads Qt's data member 'QRhiTexture *
        QRhiShaderResourceBinding::Data::StorageImageData::tex'.
        """
        #  reads the data member QRhiTexture *
        #      QRhiShaderResourceBinding::Data::StorageImageData::tex
        address = self.uglySide.call(
            'ritual_get_25QRhiShaderResourceBinding4Data16StorageImageData3'
            'tex',
        )
        from . import QRhiTexture
        return QRhiTexture._cuteAt(address)

      @level.GET
      def _getLevel(self) -> int:
        """
        Reads Qt's data member 'int
        QRhiShaderResourceBinding::Data::StorageImageData::level'.
        """
        #  reads the data member int
        #      QRhiShaderResourceBinding::Data::StorageImageData::level
        return self.uglySide.call(
            'ritual_get_25QRhiShaderResourceBinding4Data16StorageImageData5'
            'level',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @tex.SET
      def _setTex(self, value: QRhiTexture) -> None:
        """
        Writes Qt's data member 'QRhiTexture *
        QRhiShaderResourceBinding::Data::StorageImageData::tex'. Anything but
        what the member holds is refused with 'TypeException'.
        """
        from . import QRhiTexture
        if not isinstance(value, (QRhiTexture, NoneType)):
          raise TypeException('tex', value, QRhiTexture, NoneType)
        #  writes the data member QRhiTexture *
        #      QRhiShaderResourceBinding::Data::StorageImageData::tex
        self.uglySide.call(
            'ritual_set_25QRhiShaderResourceBinding4Data16StorageImageData3'
            'tex',
            self._addressOf(value),
        )

      @level.SET
      def _setLevel(self, value: int) -> None:
        """
        Writes Qt's data member 'int
        QRhiShaderResourceBinding::Data::StorageImageData::level'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('level', value, int)
        #  writes the data member int
        #      QRhiShaderResourceBinding::Data::StorageImageData::level
        self.uglySide.call(
            'ritual_set_25QRhiShaderResourceBinding4Data16StorageImageData5'
            'level',
            value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> StorageImageData:
        """
        Gives a new QRhiShaderResourceBinding::Data::StorageImageData made by
        Qt's copy constructor: a C++
        QRhiShaderResourceBinding::Data::StorageImageData of its own, which
        Python owns, holding what this one holds.
        """
        return QRhiShaderResourceBinding.Data.StorageImageData(self)

      def __deepcopy__(self, memo: dict) -> StorageImageData:
        """As '__copy__': C++ copies a QRhiShaderResourceBinding::Data::StorageImageData whole."""
        return QRhiShaderResourceBinding.Data.StorageImageData(self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QRhiShaderResourceBinding::Data::StorageImageData::StorageImageData(
        )', which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qrhishaderresourcebinding-data-storageimagedata.html
        """
        #  QRhiShaderResourceBinding::Data::StorageImageData::
        #      StorageImageData()
        self._noteCreation(
            QRhiShaderResourceBinding.Data.StorageImageData,
            lambda: Rituals.callFrom(
                'QtGui',
                'ritual_ZN25QRhiShaderResourceBinding4Data16StorageImageDat'
                'aC1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QRhiShaderResourceBinding.Data.StorageImageData,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QRhiShaderResourceBinding::Data::StorageImageData::StorageImageData(
        const QRhiShaderResourceBinding::Data::StorageImageData &other)',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qrhishaderresourcebinding-data-storageimagedata.html

        Parameters
        ----------

        other : QRhiShaderResourceBinding.Data.StorageImageData
          Passed on as a value: Qt reads the C++
          QRhiShaderResourceBinding::Data::StorageImageData, which stays
          Python's own.
        """
        #  QRhiShaderResourceBinding::Data::StorageImageData::
        #      StorageImageData(const
        #      QRhiShaderResourceBinding::Data::StorageImageData &other)
        self._noteCreation(
            QRhiShaderResourceBinding.Data.StorageImageData,
            lambda: Rituals.callFrom(
                'QtGui',
                'ritual_ZN25QRhiShaderResourceBinding4Data16StorageImageDat'
                'aC1ERKS1_',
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

    class TextureAndOrSamplerData(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's
      QRhiShaderResourceBinding::Data::TextureAndOrSamplerData: a plain
      Python object standing in front of one C++
      QRhiShaderResourceBinding::Data::TextureAndOrSamplerData.

      C++ hands a QRhiShaderResourceBinding::Data::TextureAndOrSamplerData
      around as a copy, so every C++
      QRhiShaderResourceBinding::Data::TextureAndOrSamplerData behind a cute
      one is Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      No function of Qt's
      QRhiShaderResourceBinding::Data::TextureAndOrSamplerData yet. It can be
      made from Python, in 2 ways; see '__init__'. The data members of Qt's
      QRhiShaderResourceBinding::Data::TextureAndOrSamplerData that Python
      can read are attributes, 1 in all: 'count'; see the section
      'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QRhiShaderResourceBinding::Data::TextureAndOrSamplerData::
        ~TextureAndOrSamplerData()': the destructor: Python removes its C++
        QRhiShaderResourceBinding::Data::TextureAndOrSamplerData by it, and
        has no other use for it.

      What to expect
      --------------

      - The C++ QRhiShaderResourceBinding::Data::TextureAndOrSamplerData is
        created at the first use, not by
        'QRhiShaderResourceBinding::Data::TextureAndOrSamplerData(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a
        QRhiShaderResourceBinding::Data::TextureAndOrSamplerData back gives a
        copy the ritual made for Python, in a new cute
        QRhiShaderResourceBinding::Data::TextureAndOrSamplerData.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QRhiShaderResourceBinding::Data::TextureAndOrSamplerData'

      #  Qt's '~QRhiShaderResourceBinding::Data::TextureAndOrSamplerData()'.
      #  Naming it makes this a value class: Python owns every C++
      #  QRhiShaderResourceBinding::Data::TextureAndOrSamplerData behind a
      #  cute one, and removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN25QRhiShaderResourceBinding4Data23TextureAndOrSamplerDataD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  QRhiShaderResourceBinding::Data::TextureAndOrSamplerData, each read
      #  and written by rituals of its own. A member that is a value of a
      #  class is read in place: what reading it gives stands for the member
      #  itself, so a change made through it changes this object, as in C++.
      #  One that cannot be changed has no function writing it, and writing
      #  it is refused.
      count = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @count.GET
      def _getCount(self) -> int:
        """
        Reads Qt's data member 'int
        QRhiShaderResourceBinding::Data::TextureAndOrSamplerData::count'.
        """
        #  reads the data member int
        #      QRhiShaderResourceBinding::Data::TextureAndOrSamplerData::
        #      count
        return self.uglySide.call(
            'ritual_get_25QRhiShaderResourceBinding4Data23TextureAndOrSampl'
            'erData5count',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @count.SET
      def _setCount(self, value: int) -> None:
        """
        Writes Qt's data member 'int
        QRhiShaderResourceBinding::Data::TextureAndOrSamplerData::count'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('count', value, int)
        #  writes the data member int
        #      QRhiShaderResourceBinding::Data::TextureAndOrSamplerData::
        #      count
        self.uglySide.call(
            'ritual_set_25QRhiShaderResourceBinding4Data23TextureAndOrSampl'
            'erData5count',
            value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> TextureAndOrSamplerData:
        """
        Gives a new QRhiShaderResourceBinding::Data::TextureAndOrSamplerData
        made by Qt's copy constructor: a C++
        QRhiShaderResourceBinding::Data::TextureAndOrSamplerData of its own,
        which Python owns, holding what this one holds.
        """
        return QRhiShaderResourceBinding.Data.TextureAndOrSamplerData(self)

      def __deepcopy__(self, memo: dict) -> TextureAndOrSamplerData:
        """As '__copy__': C++ copies a QRhiShaderResourceBinding::Data::TextureAndOrSamplerData whole."""
        return QRhiShaderResourceBinding.Data.TextureAndOrSamplerData(self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QRhiShaderResourceBinding::Data::TextureAndOrSamplerData::
        TextureAndOrSamplerData()', which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qrhishaderresourcebinding-data-textureandorsamplerdata.html
        """
        #  QRhiShaderResourceBinding::Data::TextureAndOrSamplerData::
        #      TextureAndOrSamplerData()
        self._noteCreation(
            QRhiShaderResourceBinding.Data.TextureAndOrSamplerData,
            lambda: Rituals.callFrom(
                'QtGui',
                'ritual_ZN25QRhiShaderResourceBinding4Data23TextureAndOrSam'
                'plerDataC1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QRhiShaderResourceBinding.Data.TextureAndOrSamplerData,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QRhiShaderResourceBinding::Data::TextureAndOrSamplerData::
        TextureAndOrSamplerData(const
        QRhiShaderResourceBinding::Data::TextureAndOrSamplerData &other)',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qrhishaderresourcebinding-data-textureandorsamplerdata.html

        Parameters
        ----------

        other : QRhiShaderResourceBinding.Data.TextureAndOrSamplerData
          Passed on as a value: Qt reads the C++
          QRhiShaderResourceBinding::Data::TextureAndOrSamplerData, which
          stays Python's own.
        """
        #  QRhiShaderResourceBinding::Data::TextureAndOrSamplerData::
        #      TextureAndOrSamplerData(const
        #      QRhiShaderResourceBinding::Data::TextureAndOrSamplerData
        #      &other)
        self._noteCreation(
            QRhiShaderResourceBinding.Data.TextureAndOrSamplerData,
            lambda: Rituals.callFrom(
                'QtGui',
                'ritual_ZN25QRhiShaderResourceBinding4Data23TextureAndOrSam'
                'plerDataC1ERKS1_',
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

    class UniformBufferData(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's
      QRhiShaderResourceBinding::Data::UniformBufferData: a plain Python
      object standing in front of one C++
      QRhiShaderResourceBinding::Data::UniformBufferData.

      C++ hands a QRhiShaderResourceBinding::Data::UniformBufferData around
      as a copy, so every C++
      QRhiShaderResourceBinding::Data::UniformBufferData behind a cute one is
      Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      No function of Qt's QRhiShaderResourceBinding::Data::UniformBufferData
      yet. It can be made from Python, in 2 ways; see '__init__'. The data
      members of Qt's QRhiShaderResourceBinding::Data::UniformBufferData that
      Python can read are attributes, 4 in all: 'buf', 'offset', 'maybeSize',
      'hasDynamicOffset'; see the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QRhiShaderResourceBinding::Data::UniformBufferData::
        ~UniformBufferData()': the destructor: Python removes its C++
        QRhiShaderResourceBinding::Data::UniformBufferData by it, and has no
        other use for it.

      What to expect
      --------------

      - The C++ QRhiShaderResourceBinding::Data::UniformBufferData is created
        at the first use, not by
        'QRhiShaderResourceBinding::Data::UniformBufferData(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a
        QRhiShaderResourceBinding::Data::UniformBufferData back gives a copy
        the ritual made for Python, in a new cute
        QRhiShaderResourceBinding::Data::UniformBufferData.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QRhiShaderResourceBinding::Data::UniformBufferData'

      #  Qt's '~QRhiShaderResourceBinding::Data::UniformBufferData()'. Naming
      #  it makes this a value class: Python owns every C++
      #  QRhiShaderResourceBinding::Data::UniformBufferData behind a cute
      #  one, and removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN25QRhiShaderResourceBinding4Data17UniformBufferDataD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  QRhiShaderResourceBinding::Data::UniformBufferData, each read and
      #  written by rituals of its own. A member that is a value of a class
      #  is read in place: what reading it gives stands for the member
      #  itself, so a change made through it changes this object, as in C++.
      #  One that cannot be changed has no function writing it, and writing
      #  it is refused.
      buf = Field()
      offset = Field()
      maybeSize = Field()
      hasDynamicOffset = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @buf.GET
      def _getBuf(self) -> Optional[QRhiBuffer]:
        """
        Reads Qt's data member 'QRhiBuffer *
        QRhiShaderResourceBinding::Data::UniformBufferData::buf'.
        """
        #  reads the data member QRhiBuffer *
        #      QRhiShaderResourceBinding::Data::UniformBufferData::buf
        address = self.uglySide.call(
            'ritual_get_25QRhiShaderResourceBinding4Data17UniformBufferData'
            '3buf',
        )
        from . import QRhiBuffer
        return QRhiBuffer._cuteAt(address)

      @offset.GET
      def _getOffset(self) -> int:
        """
        Reads Qt's data member 'quint32
        QRhiShaderResourceBinding::Data::UniformBufferData::offset'.
        """
        #  reads the data member quint32
        #      QRhiShaderResourceBinding::Data::UniformBufferData::offset
        return self.uglySide.call(
            'ritual_get_25QRhiShaderResourceBinding4Data17UniformBufferData'
            '6offset',
        )

      @maybeSize.GET
      def _getMaybeSize(self) -> int:
        """
        Reads Qt's data member 'quint32
        QRhiShaderResourceBinding::Data::UniformBufferData::maybeSize'.
        """
        #  reads the data member quint32
        #      QRhiShaderResourceBinding::Data::UniformBufferData::maybeSize
        return self.uglySide.call(
            'ritual_get_25QRhiShaderResourceBinding4Data17UniformBufferData'
            '9maybeSize',
        )

      @hasDynamicOffset.GET
      def _getHasDynamicOffset(self) -> bool:
        """
        Reads Qt's data member 'bool
        QRhiShaderResourceBinding::Data::UniformBufferData::hasDynamicOffset'.
        """
        #  reads the data member bool
        #      QRhiShaderResourceBinding::Data::UniformBufferData::
        #      hasDynamicOffset
        return self.uglySide.call(
            'ritual_get_25QRhiShaderResourceBinding4Data17UniformBufferData'
            '16hasDynamicOffset',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @buf.SET
      def _setBuf(self, value: QRhiBuffer) -> None:
        """
        Writes Qt's data member 'QRhiBuffer *
        QRhiShaderResourceBinding::Data::UniformBufferData::buf'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        from . import QRhiBuffer
        if not isinstance(value, (QRhiBuffer, NoneType)):
          raise TypeException('buf', value, QRhiBuffer, NoneType)
        #  writes the data member QRhiBuffer *
        #      QRhiShaderResourceBinding::Data::UniformBufferData::buf
        self.uglySide.call(
            'ritual_set_25QRhiShaderResourceBinding4Data17UniformBufferData'
            '3buf',
            self._addressOf(value),
        )

      @offset.SET
      def _setOffset(self, value: int) -> None:
        """
        Writes Qt's data member 'quint32
        QRhiShaderResourceBinding::Data::UniformBufferData::offset'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('offset', value, int)
        #  writes the data member quint32
        #      QRhiShaderResourceBinding::Data::UniformBufferData::offset
        self.uglySide.call(
            'ritual_set_25QRhiShaderResourceBinding4Data17UniformBufferData'
            '6offset',
            value,
        )

      @maybeSize.SET
      def _setMaybeSize(self, value: int) -> None:
        """
        Writes Qt's data member 'quint32
        QRhiShaderResourceBinding::Data::UniformBufferData::maybeSize'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('maybeSize', value, int)
        #  writes the data member quint32
        #      QRhiShaderResourceBinding::Data::UniformBufferData::maybeSize
        self.uglySide.call(
            'ritual_set_25QRhiShaderResourceBinding4Data17UniformBufferData'
            '9maybeSize',
            value,
        )

      @hasDynamicOffset.SET
      def _setHasDynamicOffset(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        QRhiShaderResourceBinding::Data::UniformBufferData::hasDynamicOffset'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('hasDynamicOffset', value, bool)
        #  writes the data member bool
        #      QRhiShaderResourceBinding::Data::UniformBufferData::
        #      hasDynamicOffset
        self.uglySide.call(
            'ritual_set_25QRhiShaderResourceBinding4Data17UniformBufferData'
            '16hasDynamicOffset',
            value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> UniformBufferData:
        """
        Gives a new QRhiShaderResourceBinding::Data::UniformBufferData made
        by Qt's copy constructor: a C++
        QRhiShaderResourceBinding::Data::UniformBufferData of its own, which
        Python owns, holding what this one holds.
        """
        return QRhiShaderResourceBinding.Data.UniformBufferData(self)

      def __deepcopy__(self, memo: dict) -> UniformBufferData:
        """As '__copy__': C++ copies a QRhiShaderResourceBinding::Data::UniformBufferData whole."""
        return QRhiShaderResourceBinding.Data.UniformBufferData(self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QRhiShaderResourceBinding::Data::UniformBufferData::
        UniformBufferData()', which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qrhishaderresourcebinding-data-uniformbufferdata.html
        """
        #  QRhiShaderResourceBinding::Data::UniformBufferData::
        #      UniformBufferData()
        self._noteCreation(
            QRhiShaderResourceBinding.Data.UniformBufferData,
            lambda: Rituals.callFrom(
                'QtGui',
                'ritual_ZN25QRhiShaderResourceBinding4Data17UniformBufferDa'
                'taC1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QRhiShaderResourceBinding.Data.UniformBufferData,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QRhiShaderResourceBinding::Data::UniformBufferData::
        UniformBufferData(const
        QRhiShaderResourceBinding::Data::UniformBufferData &other)', which is
        called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qrhishaderresourcebinding-data-uniformbufferdata.html

        Parameters
        ----------

        other : QRhiShaderResourceBinding.Data.UniformBufferData
          Passed on as a value: Qt reads the C++
          QRhiShaderResourceBinding::Data::UniformBufferData, which stays
          Python's own.
        """
        #  QRhiShaderResourceBinding::Data::UniformBufferData::
        #      UniformBufferData(const
        #      QRhiShaderResourceBinding::Data::UniformBufferData &other)
        self._noteCreation(
            QRhiShaderResourceBinding.Data.UniformBufferData,
            lambda: Rituals.callFrom(
                'QtGui',
                'ritual_ZN25QRhiShaderResourceBinding4Data17UniformBufferDa'
                'taC1ERKS1_',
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

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRhiShaderResourceBinding::Data'

    #  Qt's '~QRhiShaderResourceBinding::Data()'. Naming it makes this a
    #  value class: Python owns every C++ QRhiShaderResourceBinding::Data
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN25QRhiShaderResourceBinding4DataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRhiShaderResourceBinding::Data, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    binding = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @binding.GET
    def _getBinding(self) -> int:
      """
      Reads Qt's data member 'int QRhiShaderResourceBinding::Data::binding'.
      """
      #  reads the data member int QRhiShaderResourceBinding::Data::binding
      return self.uglySide.call(
          'ritual_get_25QRhiShaderResourceBinding4Data7binding',
      )

    def arraySize(self) -> int:
      """
      Calls Qt's 'int QRhiShaderResourceBinding::Data::arraySize() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhishaderresourcebinding-data.html#arraySize
      """
      #  int QRhiShaderResourceBinding::Data::arraySize() const
      return self.uglySide.call(
          'ritual_ZNK25QRhiShaderResourceBinding4Data9arraySizeEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @binding.SET
    def _setBinding(self, value: int) -> None:
      """
      Writes Qt's data member 'int QRhiShaderResourceBinding::Data::binding'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('binding', value, int)
      #  writes the data member int QRhiShaderResourceBinding::Data::binding
      self.uglySide.call(
          'ritual_set_25QRhiShaderResourceBinding4Data7binding', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Data:
      """
      Gives a new QRhiShaderResourceBinding::Data made by Qt's copy
      constructor: a C++ QRhiShaderResourceBinding::Data of its own, which
      Python owns, holding what this one holds.
      """
      return QRhiShaderResourceBinding.Data(self)

    def __deepcopy__(self, memo: dict) -> Data:
      """As '__copy__': C++ copies a QRhiShaderResourceBinding::Data whole."""
      return QRhiShaderResourceBinding.Data(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRhiShaderResourceBinding::Data::Data()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhishaderresourcebinding-data.html#Data
      """
      #  QRhiShaderResourceBinding::Data::Data()
      self._noteCreation(
          QRhiShaderResourceBinding.Data, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN25QRhiShaderResourceBinding4DataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QRhiShaderResourceBinding.Data) -> None:
      """
      Notes what was given, for Qt's
      'QRhiShaderResourceBinding::Data::Data(const
      QRhiShaderResourceBinding::Data &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhishaderresourcebinding-data.html#Data

      Parameters
      ----------

      other : QRhiShaderResourceBinding.Data
        Passed on as a value: Qt reads the C++
        QRhiShaderResourceBinding::Data, which stays Python's own.
      """
      #  QRhiShaderResourceBinding::Data::Data(const
      #      QRhiShaderResourceBinding::Data &other)
      self._noteCreation(
          QRhiShaderResourceBinding.Data, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN25QRhiShaderResourceBinding4DataC1ERKS0_',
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
    def serialize(*__, **_) -> Never:
      """
      Qt's 'QRhiShaderResourceBinding::Data::serialize': a template: a
      pattern and no single function.
      """
      raise NotImplementedError(
          "'QRhiShaderResourceBinding.Data.serialize' has no cute function "
          "yet. Qt's 'QRhiShaderResourceBinding::Data::serialize': a "
          "template: a pattern and no single function.")

  class TextureAndSampler(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiShaderResourceBinding::TextureAndSampler: a
    plain Python object standing in front of one C++
    QRhiShaderResourceBinding::TextureAndSampler.

    C++ hands a QRhiShaderResourceBinding::TextureAndSampler around as a
    copy, so every C++ QRhiShaderResourceBinding::TextureAndSampler behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QRhiShaderResourceBinding::TextureAndSampler yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QRhiShaderResourceBinding::TextureAndSampler that Python can read
    are attributes, 2 in all: 'tex', 'sampler'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QRhiShaderResourceBinding::TextureAndSampler::~TextureAndSampler()':
      the destructor: Python removes its C++
      QRhiShaderResourceBinding::TextureAndSampler by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QRhiShaderResourceBinding::TextureAndSampler is created at the
      first use, not by 'QRhiShaderResourceBinding::TextureAndSampler(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRhiShaderResourceBinding::TextureAndSampler back
      gives a copy the ritual made for Python, in a new cute
      QRhiShaderResourceBinding::TextureAndSampler.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRhiShaderResourceBinding::TextureAndSampler'

    #  Qt's '~QRhiShaderResourceBinding::TextureAndSampler()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QRhiShaderResourceBinding::TextureAndSampler behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN25QRhiShaderResourceBinding17TextureAndSamplerD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRhiShaderResourceBinding::TextureAndSampler,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    tex = Field()
    sampler = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @tex.GET
    def _getTex(self) -> Optional[QRhiTexture]:
      """
      Reads Qt's data member 'QRhiTexture *
      QRhiShaderResourceBinding::TextureAndSampler::tex'.
      """
      #  reads the data member QRhiTexture *
      #      QRhiShaderResourceBinding::TextureAndSampler::tex
      address = self.uglySide.call(
          'ritual_get_25QRhiShaderResourceBinding17TextureAndSampler3tex',
      )
      from . import QRhiTexture
      return QRhiTexture._cuteAt(address)

    @sampler.GET
    def _getSampler(self) -> Optional[QRhiSampler]:
      """
      Reads Qt's data member 'QRhiSampler *
      QRhiShaderResourceBinding::TextureAndSampler::sampler'.
      """
      #  reads the data member QRhiSampler *
      #      QRhiShaderResourceBinding::TextureAndSampler::sampler
      address = self.uglySide.call(
          'ritual_get_25QRhiShaderResourceBinding17TextureAndSampler7sample'
          'r',
      )
      from . import QRhiSampler
      return QRhiSampler._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @tex.SET
    def _setTex(self, value: QRhiTexture) -> None:
      """
      Writes Qt's data member 'QRhiTexture *
      QRhiShaderResourceBinding::TextureAndSampler::tex'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QRhiTexture
      if not isinstance(value, (QRhiTexture, NoneType)):
        raise TypeException('tex', value, QRhiTexture, NoneType)
      #  writes the data member QRhiTexture *
      #      QRhiShaderResourceBinding::TextureAndSampler::tex
      self.uglySide.call(
          'ritual_set_25QRhiShaderResourceBinding17TextureAndSampler3tex',
          self._addressOf(value),
      )

    @sampler.SET
    def _setSampler(self, value: QRhiSampler) -> None:
      """
      Writes Qt's data member 'QRhiSampler *
      QRhiShaderResourceBinding::TextureAndSampler::sampler'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from . import QRhiSampler
      if not isinstance(value, (QRhiSampler, NoneType)):
        raise TypeException('sampler', value, QRhiSampler, NoneType)
      #  writes the data member QRhiSampler *
      #      QRhiShaderResourceBinding::TextureAndSampler::sampler
      self.uglySide.call(
          'ritual_set_25QRhiShaderResourceBinding17TextureAndSampler7sample'
          'r',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TextureAndSampler:
      """
      Gives a new QRhiShaderResourceBinding::TextureAndSampler made by Qt's
      copy constructor: a C++ QRhiShaderResourceBinding::TextureAndSampler of
      its own, which Python owns, holding what this one holds.
      """
      return QRhiShaderResourceBinding.TextureAndSampler(self)

    def __deepcopy__(self, memo: dict) -> TextureAndSampler:
      """As '__copy__': C++ copies a QRhiShaderResourceBinding::TextureAndSampler whole."""
      return QRhiShaderResourceBinding.TextureAndSampler(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRhiShaderResourceBinding::TextureAndSampler::TextureAndSampler()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhishaderresourcebinding-textureandsampler.html
      """
      #  QRhiShaderResourceBinding::TextureAndSampler::TextureAndSampler()
      self._noteCreation(
          QRhiShaderResourceBinding.TextureAndSampler,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN25QRhiShaderResourceBinding17TextureAndSamplerC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QRhiShaderResourceBinding.TextureAndSampler,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QRhiShaderResourceBinding::TextureAndSampler::TextureAndSampler(const
      QRhiShaderResourceBinding::TextureAndSampler &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhishaderresourcebinding-textureandsampler.html

      Parameters
      ----------

      other : QRhiShaderResourceBinding.TextureAndSampler
        Passed on as a value: Qt reads the C++
        QRhiShaderResourceBinding::TextureAndSampler, which stays Python's
        own.
      """
      #  QRhiShaderResourceBinding::TextureAndSampler::TextureAndSampler(
      #      const QRhiShaderResourceBinding::TextureAndSampler &other)
      self._noteCreation(
          QRhiShaderResourceBinding.TextureAndSampler,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN25QRhiShaderResourceBinding17TextureAndSamplerC1ERK'
              'S0_',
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
  @overload(int, StageFlags, QRhiBuffer)
  @overload(int, StageFlags, NoneType)
  def uniformBuffer(
      binding: int,
      stage: StageFlags,
      buf: Optional[QRhiBuffer],
  ) -> QRhiShaderResourceBinding:
    """
    Calls Qt's 'QRhiShaderResourceBinding
    QRhiShaderResourceBinding::uniformBuffer(int binding, StageFlags stage,
    QRhiBuffer *buf)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebinding.html#uniformBuffer

    Parameters
    ----------

    binding : int
      Passed on as it is.

    stage : StageFlags
      Passed on as its number.

    buf : Optional[QRhiBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QRhiShaderResourceBinding
      A new cute QRhiShaderResourceBinding around the copy Qt gave back.
      Python owns it.
    """
    #  QRhiShaderResourceBinding QRhiShaderResourceBinding::uniformBuffer(int
    #      binding, StageFlags stage, QRhiBuffer *buf)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN25QRhiShaderResourceBinding13uniformBufferEi6QFlagsINS_9S'
        'tageFlagEEP10QRhiBuffer',
        binding, stage.value, CuteMixin._addressOf(buf),
    )
    return QRhiShaderResourceBinding._cuteOwning(address)

  @staticmethod
  @overload(int, StageFlags, QRhiBuffer, int, int)
  @overload(int, StageFlags, NoneType, int, int)
  def uniformBuffer(
      binding: int,
      stage: StageFlags,
      buf: Optional[QRhiBuffer],
      offset: int,
      size: int,
  ) -> QRhiShaderResourceBinding:
    """
    Calls Qt's 'QRhiShaderResourceBinding
    QRhiShaderResourceBinding::uniformBuffer(int binding, StageFlags stage,
    QRhiBuffer *buf, quint32 offset, quint32 size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebinding.html#uniformBuffer

    Parameters
    ----------

    binding : int
      Passed on as it is.

    stage : StageFlags
      Passed on as its number.

    buf : Optional[QRhiBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    offset : int
      Passed on as it is.

    size : int
      Passed on as it is.

    Returns
    -------

    QRhiShaderResourceBinding
      A new cute QRhiShaderResourceBinding around the copy Qt gave back.
      Python owns it.
    """
    #  QRhiShaderResourceBinding QRhiShaderResourceBinding::uniformBuffer(int
    #      binding, StageFlags stage, QRhiBuffer *buf, quint32 offset,
    #      quint32 size)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN25QRhiShaderResourceBinding13uniformBufferEi6QFlagsINS_9S'
        'tageFlagEEP10QRhiBufferjj',
        binding, stage.value, CuteMixin._addressOf(buf), offset, size,
    )
    return QRhiShaderResourceBinding._cuteOwning(address)

  @staticmethod
  @overload(int, StageFlags, QRhiBuffer, int)
  @overload(int, StageFlags, NoneType, int)
  def uniformBufferWithDynamicOffset(
      binding: int,
      stage: StageFlags,
      buf: Optional[QRhiBuffer],
      size: int,
  ) -> QRhiShaderResourceBinding:
    """
    Calls Qt's 'QRhiShaderResourceBinding
    QRhiShaderResourceBinding::uniformBufferWithDynamicOffset(int binding,
    StageFlags stage, QRhiBuffer *buf, quint32 size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebinding.html

    Parameters
    ----------

    binding : int
      Passed on as it is.

    stage : StageFlags
      Passed on as its number.

    buf : Optional[QRhiBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    size : int
      Passed on as it is.

    Returns
    -------

    QRhiShaderResourceBinding
      A new cute QRhiShaderResourceBinding around the copy Qt gave back.
      Python owns it.
    """
    #  QRhiShaderResourceBinding
    #      QRhiShaderResourceBinding::uniformBufferWithDynamicOffset(int
    #      binding, StageFlags stage, QRhiBuffer *buf, quint32 size)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN25QRhiShaderResourceBinding30uniformBufferWithDynamicOffs'
        'etEi6QFlagsINS_9StageFlagEEP10QRhiBufferj',
        binding, stage.value, CuteMixin._addressOf(buf), size,
    )
    return QRhiShaderResourceBinding._cuteOwning(address)

  @staticmethod
  @overload(int, StageFlags, QRhiTexture, QRhiSampler)
  @overload(int, StageFlags, QRhiTexture, NoneType)
  @overload(int, StageFlags, NoneType, QRhiSampler)
  @overload(int, StageFlags, NoneType, NoneType)
  def sampledTexture(
      binding: int,
      stage: StageFlags,
      tex: Optional[QRhiTexture],
      sampler: Optional[QRhiSampler],
  ) -> QRhiShaderResourceBinding:
    """
    Calls Qt's 'QRhiShaderResourceBinding
    QRhiShaderResourceBinding::sampledTexture(int binding, StageFlags stage,
    QRhiTexture *tex, QRhiSampler *sampler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebinding.html#sampledTexture

    Parameters
    ----------

    binding : int
      Passed on as it is.

    stage : StageFlags
      Passed on as its number.

    tex : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    sampler : Optional[QRhiSampler]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QRhiShaderResourceBinding
      A new cute QRhiShaderResourceBinding around the copy Qt gave back.
      Python owns it.
    """
    #  QRhiShaderResourceBinding
    #      QRhiShaderResourceBinding::sampledTexture(int binding, StageFlags
    #      stage, QRhiTexture *tex, QRhiSampler *sampler)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN25QRhiShaderResourceBinding14sampledTextureEi6QFlagsINS_9'
        'StageFlagEEP11QRhiTextureP11QRhiSampler',
        binding, stage.value, CuteMixin._addressOf(tex),
        CuteMixin._addressOf(sampler),
    )
    return QRhiShaderResourceBinding._cuteOwning(address)

  @staticmethod
  @overload(int, StageFlags, int, TextureAndSampler)
  @overload(int, StageFlags, int, NoneType)
  def sampledTextures(
      binding: int,
      stage: StageFlags,
      count: int,
      texSamplers: Optional[TextureAndSampler],
  ) -> QRhiShaderResourceBinding:
    """
    Calls Qt's 'QRhiShaderResourceBinding
    QRhiShaderResourceBinding::sampledTextures(int binding, StageFlags stage,
    int count, const TextureAndSampler *texSamplers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebinding.html#sampledTextures

    Parameters
    ----------

    binding : int
      Passed on as it is.

    stage : StageFlags
      Passed on as its number.

    count : int
      Passed on as it is.

    texSamplers : Optional[TextureAndSampler]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QRhiShaderResourceBinding
      A new cute QRhiShaderResourceBinding around the copy Qt gave back.
      Python owns it.
    """
    #  QRhiShaderResourceBinding
    #      QRhiShaderResourceBinding::sampledTextures(int binding, StageFlags
    #      stage, int count, const TextureAndSampler *texSamplers)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN25QRhiShaderResourceBinding15sampledTexturesEi6QFlagsINS_'
        '9StageFlagEEiPKNS_17TextureAndSamplerE',
        binding, stage.value, count, CuteMixin._addressOf(texSamplers),
    )
    return QRhiShaderResourceBinding._cuteOwning(address)

  @staticmethod
  @overload(int, StageFlags, QRhiTexture)
  @overload(int, StageFlags, NoneType)
  def texture(
      binding: int,
      stage: StageFlags,
      tex: Optional[QRhiTexture],
  ) -> QRhiShaderResourceBinding:
    """
    Calls Qt's 'QRhiShaderResourceBinding
    QRhiShaderResourceBinding::texture(int binding, StageFlags stage,
    QRhiTexture *tex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebinding.html#texture

    Parameters
    ----------

    binding : int
      Passed on as it is.

    stage : StageFlags
      Passed on as its number.

    tex : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QRhiShaderResourceBinding
      A new cute QRhiShaderResourceBinding around the copy Qt gave back.
      Python owns it.
    """
    #  QRhiShaderResourceBinding QRhiShaderResourceBinding::texture(int
    #      binding, StageFlags stage, QRhiTexture *tex)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN25QRhiShaderResourceBinding7textureEi6QFlagsINS_9StageFla'
        'gEEP11QRhiTexture',
        binding, stage.value, CuteMixin._addressOf(tex),
    )
    return QRhiShaderResourceBinding._cuteOwning(address)

  @staticmethod
  @overload(int, StageFlags, int, object)
  def textures(
      binding: int,
      stage: StageFlags,
      count: int,
      tex: object,
  ) -> QRhiShaderResourceBinding:
    """
    Calls Qt's 'QRhiShaderResourceBinding
    QRhiShaderResourceBinding::textures(int binding, StageFlags stage, int
    count, QRhiTexture **tex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebinding.html#textures

    Parameters
    ----------

    binding : int
      Passed on as it is.

    stage : StageFlags
      Passed on as its number.

    count : int
      Passed on as it is.

    tex : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    QRhiShaderResourceBinding
      A new cute QRhiShaderResourceBinding around the copy Qt gave back.
      Python owns it.
    """
    #  QRhiShaderResourceBinding QRhiShaderResourceBinding::textures(int
    #      binding, StageFlags stage, int count, QRhiTexture **tex)
    tex = CuteMixin._memoryOf(tex, ctypes.c_void_p, True)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN25QRhiShaderResourceBinding8texturesEi6QFlagsINS_9StageFl'
        'agEEiPP11QRhiTexture',
        binding, stage.value, count, tex[0],
    )
    return QRhiShaderResourceBinding._cuteOwning(address)

  @staticmethod
  @overload(int, StageFlags, QRhiSampler)
  @overload(int, StageFlags, NoneType)
  def sampler(
      binding: int,
      stage: StageFlags,
      sampler: Optional[QRhiSampler],
  ) -> QRhiShaderResourceBinding:
    """
    Calls Qt's 'QRhiShaderResourceBinding
    QRhiShaderResourceBinding::sampler(int binding, StageFlags stage,
    QRhiSampler *sampler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebinding.html#sampler

    Parameters
    ----------

    binding : int
      Passed on as it is.

    stage : StageFlags
      Passed on as its number.

    sampler : Optional[QRhiSampler]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QRhiShaderResourceBinding
      A new cute QRhiShaderResourceBinding around the copy Qt gave back.
      Python owns it.
    """
    #  QRhiShaderResourceBinding QRhiShaderResourceBinding::sampler(int
    #      binding, StageFlags stage, QRhiSampler *sampler)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN25QRhiShaderResourceBinding7samplerEi6QFlagsINS_9StageFla'
        'gEEP11QRhiSampler',
        binding, stage.value, CuteMixin._addressOf(sampler),
    )
    return QRhiShaderResourceBinding._cuteOwning(address)

  @staticmethod
  @overload(int, StageFlags, QRhiTexture, int)
  @overload(int, StageFlags, NoneType, int)
  def imageLoad(
      binding: int,
      stage: StageFlags,
      tex: Optional[QRhiTexture],
      level: int,
  ) -> QRhiShaderResourceBinding:
    """
    Calls Qt's 'QRhiShaderResourceBinding
    QRhiShaderResourceBinding::imageLoad(int binding, StageFlags stage,
    QRhiTexture *tex, int level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebinding.html#imageLoad

    Parameters
    ----------

    binding : int
      Passed on as it is.

    stage : StageFlags
      Passed on as its number.

    tex : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    level : int
      Passed on as it is.

    Returns
    -------

    QRhiShaderResourceBinding
      A new cute QRhiShaderResourceBinding around the copy Qt gave back.
      Python owns it.
    """
    #  QRhiShaderResourceBinding QRhiShaderResourceBinding::imageLoad(int
    #      binding, StageFlags stage, QRhiTexture *tex, int level)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN25QRhiShaderResourceBinding9imageLoadEi6QFlagsINS_9StageF'
        'lagEEP11QRhiTexturei',
        binding, stage.value, CuteMixin._addressOf(tex), level,
    )
    return QRhiShaderResourceBinding._cuteOwning(address)

  @staticmethod
  @overload(int, StageFlags, QRhiTexture, int)
  @overload(int, StageFlags, NoneType, int)
  def imageStore(
      binding: int,
      stage: StageFlags,
      tex: Optional[QRhiTexture],
      level: int,
  ) -> QRhiShaderResourceBinding:
    """
    Calls Qt's 'QRhiShaderResourceBinding
    QRhiShaderResourceBinding::imageStore(int binding, StageFlags stage,
    QRhiTexture *tex, int level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebinding.html#imageStore

    Parameters
    ----------

    binding : int
      Passed on as it is.

    stage : StageFlags
      Passed on as its number.

    tex : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    level : int
      Passed on as it is.

    Returns
    -------

    QRhiShaderResourceBinding
      A new cute QRhiShaderResourceBinding around the copy Qt gave back.
      Python owns it.
    """
    #  QRhiShaderResourceBinding QRhiShaderResourceBinding::imageStore(int
    #      binding, StageFlags stage, QRhiTexture *tex, int level)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN25QRhiShaderResourceBinding10imageStoreEi6QFlagsINS_9Stag'
        'eFlagEEP11QRhiTexturei',
        binding, stage.value, CuteMixin._addressOf(tex), level,
    )
    return QRhiShaderResourceBinding._cuteOwning(address)

  @staticmethod
  @overload(int, StageFlags, QRhiTexture, int)
  @overload(int, StageFlags, NoneType, int)
  def imageLoadStore(
      binding: int,
      stage: StageFlags,
      tex: Optional[QRhiTexture],
      level: int,
  ) -> QRhiShaderResourceBinding:
    """
    Calls Qt's 'QRhiShaderResourceBinding
    QRhiShaderResourceBinding::imageLoadStore(int binding, StageFlags stage,
    QRhiTexture *tex, int level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebinding.html#imageLoadStore

    Parameters
    ----------

    binding : int
      Passed on as it is.

    stage : StageFlags
      Passed on as its number.

    tex : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    level : int
      Passed on as it is.

    Returns
    -------

    QRhiShaderResourceBinding
      A new cute QRhiShaderResourceBinding around the copy Qt gave back.
      Python owns it.
    """
    #  QRhiShaderResourceBinding
    #      QRhiShaderResourceBinding::imageLoadStore(int binding, StageFlags
    #      stage, QRhiTexture *tex, int level)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN25QRhiShaderResourceBinding14imageLoadStoreEi6QFlagsINS_9'
        'StageFlagEEP11QRhiTexturei',
        binding, stage.value, CuteMixin._addressOf(tex), level,
    )
    return QRhiShaderResourceBinding._cuteOwning(address)

  @staticmethod
  @overload(int, StageFlags, QRhiBuffer)
  @overload(int, StageFlags, NoneType)
  def bufferLoad(
      binding: int,
      stage: StageFlags,
      buf: Optional[QRhiBuffer],
  ) -> QRhiShaderResourceBinding:
    """
    Calls Qt's 'QRhiShaderResourceBinding
    QRhiShaderResourceBinding::bufferLoad(int binding, StageFlags stage,
    QRhiBuffer *buf)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebinding.html#bufferLoad

    Parameters
    ----------

    binding : int
      Passed on as it is.

    stage : StageFlags
      Passed on as its number.

    buf : Optional[QRhiBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QRhiShaderResourceBinding
      A new cute QRhiShaderResourceBinding around the copy Qt gave back.
      Python owns it.
    """
    #  QRhiShaderResourceBinding QRhiShaderResourceBinding::bufferLoad(int
    #      binding, StageFlags stage, QRhiBuffer *buf)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN25QRhiShaderResourceBinding10bufferLoadEi6QFlagsINS_9Stag'
        'eFlagEEP10QRhiBuffer',
        binding, stage.value, CuteMixin._addressOf(buf),
    )
    return QRhiShaderResourceBinding._cuteOwning(address)

  @staticmethod
  @overload(int, StageFlags, QRhiBuffer, int, int)
  @overload(int, StageFlags, NoneType, int, int)
  def bufferLoad(
      binding: int,
      stage: StageFlags,
      buf: Optional[QRhiBuffer],
      offset: int,
      size: int,
  ) -> QRhiShaderResourceBinding:
    """
    Calls Qt's 'QRhiShaderResourceBinding
    QRhiShaderResourceBinding::bufferLoad(int binding, StageFlags stage,
    QRhiBuffer *buf, quint32 offset, quint32 size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebinding.html#bufferLoad

    Parameters
    ----------

    binding : int
      Passed on as it is.

    stage : StageFlags
      Passed on as its number.

    buf : Optional[QRhiBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    offset : int
      Passed on as it is.

    size : int
      Passed on as it is.

    Returns
    -------

    QRhiShaderResourceBinding
      A new cute QRhiShaderResourceBinding around the copy Qt gave back.
      Python owns it.
    """
    #  QRhiShaderResourceBinding QRhiShaderResourceBinding::bufferLoad(int
    #      binding, StageFlags stage, QRhiBuffer *buf, quint32 offset,
    #      quint32 size)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN25QRhiShaderResourceBinding10bufferLoadEi6QFlagsINS_9Stag'
        'eFlagEEP10QRhiBufferjj',
        binding, stage.value, CuteMixin._addressOf(buf), offset, size,
    )
    return QRhiShaderResourceBinding._cuteOwning(address)

  @staticmethod
  @overload(int, StageFlags, QRhiBuffer)
  @overload(int, StageFlags, NoneType)
  def bufferStore(
      binding: int,
      stage: StageFlags,
      buf: Optional[QRhiBuffer],
  ) -> QRhiShaderResourceBinding:
    """
    Calls Qt's 'QRhiShaderResourceBinding
    QRhiShaderResourceBinding::bufferStore(int binding, StageFlags stage,
    QRhiBuffer *buf)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebinding.html#bufferStore

    Parameters
    ----------

    binding : int
      Passed on as it is.

    stage : StageFlags
      Passed on as its number.

    buf : Optional[QRhiBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QRhiShaderResourceBinding
      A new cute QRhiShaderResourceBinding around the copy Qt gave back.
      Python owns it.
    """
    #  QRhiShaderResourceBinding QRhiShaderResourceBinding::bufferStore(int
    #      binding, StageFlags stage, QRhiBuffer *buf)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN25QRhiShaderResourceBinding11bufferStoreEi6QFlagsINS_9Sta'
        'geFlagEEP10QRhiBuffer',
        binding, stage.value, CuteMixin._addressOf(buf),
    )
    return QRhiShaderResourceBinding._cuteOwning(address)

  @staticmethod
  @overload(int, StageFlags, QRhiBuffer, int, int)
  @overload(int, StageFlags, NoneType, int, int)
  def bufferStore(
      binding: int,
      stage: StageFlags,
      buf: Optional[QRhiBuffer],
      offset: int,
      size: int,
  ) -> QRhiShaderResourceBinding:
    """
    Calls Qt's 'QRhiShaderResourceBinding
    QRhiShaderResourceBinding::bufferStore(int binding, StageFlags stage,
    QRhiBuffer *buf, quint32 offset, quint32 size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebinding.html#bufferStore

    Parameters
    ----------

    binding : int
      Passed on as it is.

    stage : StageFlags
      Passed on as its number.

    buf : Optional[QRhiBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    offset : int
      Passed on as it is.

    size : int
      Passed on as it is.

    Returns
    -------

    QRhiShaderResourceBinding
      A new cute QRhiShaderResourceBinding around the copy Qt gave back.
      Python owns it.
    """
    #  QRhiShaderResourceBinding QRhiShaderResourceBinding::bufferStore(int
    #      binding, StageFlags stage, QRhiBuffer *buf, quint32 offset,
    #      quint32 size)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN25QRhiShaderResourceBinding11bufferStoreEi6QFlagsINS_9Sta'
        'geFlagEEP10QRhiBufferjj',
        binding, stage.value, CuteMixin._addressOf(buf), offset, size,
    )
    return QRhiShaderResourceBinding._cuteOwning(address)

  @staticmethod
  @overload(int, StageFlags, QRhiBuffer)
  @overload(int, StageFlags, NoneType)
  def bufferLoadStore(
      binding: int,
      stage: StageFlags,
      buf: Optional[QRhiBuffer],
  ) -> QRhiShaderResourceBinding:
    """
    Calls Qt's 'QRhiShaderResourceBinding
    QRhiShaderResourceBinding::bufferLoadStore(int binding, StageFlags stage,
    QRhiBuffer *buf)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebinding.html#bufferLoadStore

    Parameters
    ----------

    binding : int
      Passed on as it is.

    stage : StageFlags
      Passed on as its number.

    buf : Optional[QRhiBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QRhiShaderResourceBinding
      A new cute QRhiShaderResourceBinding around the copy Qt gave back.
      Python owns it.
    """
    #  QRhiShaderResourceBinding
    #      QRhiShaderResourceBinding::bufferLoadStore(int binding, StageFlags
    #      stage, QRhiBuffer *buf)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN25QRhiShaderResourceBinding15bufferLoadStoreEi6QFlagsINS_'
        '9StageFlagEEP10QRhiBuffer',
        binding, stage.value, CuteMixin._addressOf(buf),
    )
    return QRhiShaderResourceBinding._cuteOwning(address)

  @staticmethod
  @overload(int, StageFlags, QRhiBuffer, int, int)
  @overload(int, StageFlags, NoneType, int, int)
  def bufferLoadStore(
      binding: int,
      stage: StageFlags,
      buf: Optional[QRhiBuffer],
      offset: int,
      size: int,
  ) -> QRhiShaderResourceBinding:
    """
    Calls Qt's 'QRhiShaderResourceBinding
    QRhiShaderResourceBinding::bufferLoadStore(int binding, StageFlags stage,
    QRhiBuffer *buf, quint32 offset, quint32 size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebinding.html#bufferLoadStore

    Parameters
    ----------

    binding : int
      Passed on as it is.

    stage : StageFlags
      Passed on as its number.

    buf : Optional[QRhiBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    offset : int
      Passed on as it is.

    size : int
      Passed on as it is.

    Returns
    -------

    QRhiShaderResourceBinding
      A new cute QRhiShaderResourceBinding around the copy Qt gave back.
      Python owns it.
    """
    #  QRhiShaderResourceBinding
    #      QRhiShaderResourceBinding::bufferLoadStore(int binding, StageFlags
    #      stage, QRhiBuffer *buf, quint32 offset, quint32 size)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN25QRhiShaderResourceBinding15bufferLoadStoreEi6QFlagsINS_'
        '9StageFlagEEP10QRhiBufferjj',
        binding, stage.value, CuteMixin._addressOf(buf), offset, size,
    )
    return QRhiShaderResourceBinding._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiShaderResourceBinding'

  #  Qt's '~QRhiShaderResourceBinding()'. Naming it makes this a value class:
  #  Python owns every C++ QRhiShaderResourceBinding behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QRhiShaderResourceBindingD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiShaderResourceBinding, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Data:
    """
    Reads Qt's data member 'QRhiShaderResourceBinding::Data
    QRhiShaderResourceBinding::d' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QRhiShaderResourceBinding. It keeps this object alive while it is held.
    """
    #  reads the data member Data QRhiShaderResourceBinding::d
    address = self.uglySide.call('ritual_get_25QRhiShaderResourceBinding1d')
    return QRhiShaderResourceBinding.Data._cuteInside(address, self)

  @overload(THIS)
  def isLayoutCompatible(self, other: QRhiShaderResourceBinding) -> bool:
    """
    Calls Qt's 'bool QRhiShaderResourceBinding::isLayoutCompatible(const
    QRhiShaderResourceBinding &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebinding.html#isLayoutCompatible

    Parameters
    ----------

    other : QRhiShaderResourceBinding
      Passed on as a value: Qt reads the C++ QRhiShaderResourceBinding, which
      stays Python's own.
    """
    #  bool QRhiShaderResourceBinding::isLayoutCompatible(const
    #      QRhiShaderResourceBinding &other) const
    return self.uglySide.call(
        'ritual_ZNK25QRhiShaderResourceBinding18isLayoutCompatibleERKS_',
        self._valueOf(other),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: Data) -> None:
    """
    Writes Qt's data member 'QRhiShaderResourceBinding::Data
    QRhiShaderResourceBinding::d'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QRhiShaderResourceBinding.Data):
      raise TypeException('d', value, QRhiShaderResourceBinding.Data)
    #  writes the data member Data QRhiShaderResourceBinding::d
    self.uglySide.call(
        'ritual_set_25QRhiShaderResourceBinding1d', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiShaderResourceBinding:
    """
    Gives a new QRhiShaderResourceBinding made by Qt's copy constructor: a
    C++ QRhiShaderResourceBinding of its own, which Python owns, holding what
    this one holds.
    """
    return QRhiShaderResourceBinding(self)

  def __deepcopy__(self, memo: dict) -> QRhiShaderResourceBinding:
    """As '__copy__': C++ copies a QRhiShaderResourceBinding whole."""
    return QRhiShaderResourceBinding(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiShaderResourceBinding::QRhiShaderResourceBinding()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebinding.html
    """
    #  QRhiShaderResourceBinding::QRhiShaderResourceBinding()
    self._noteCreation(QRhiShaderResourceBinding, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN25QRhiShaderResourceBindingC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRhiShaderResourceBinding) -> None:
    """
    Notes what was given, for Qt's
    'QRhiShaderResourceBinding::QRhiShaderResourceBinding(const
    QRhiShaderResourceBinding &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebinding.html

    Parameters
    ----------

    other : QRhiShaderResourceBinding
      Passed on as a value: Qt reads the C++ QRhiShaderResourceBinding, which
      stays Python's own.
    """
    #  QRhiShaderResourceBinding::QRhiShaderResourceBinding(const
    #      QRhiShaderResourceBinding &other)
    self._noteCreation(QRhiShaderResourceBinding, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN25QRhiShaderResourceBindingC1ERKS_',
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

  @staticmethod
  def serializeLayoutDescription(
      bindings: Iterable[QRhiShaderResourceBinding],
  ) -> QList['quint32']:
    """
    Gives the numbers Qt describes the layout of bindings by, as Qt's
    template 'void
    QRhiShaderResourceBinding::serializeLayoutDescription<Output>(const
    QRhiShaderResourceBinding *first, const QRhiShaderResourceBinding
    *last, Output dst)' writes them: the pair of addresses of C++ is one
    iterable of Python, and the numbers C++ writes through 'dst' come
    back, as 'serializeLayoutDescription([first, second])'. Written by
    hand: a ritual written by hand runs Qt's template over the objects,
    with a 'std::back_inserter' of a 'QList<quint32>' as 'Output'.

    Qt writes its 'LAYOUT_DESC_ENTRIES_PER_BINDING' numbers, 4, for each
    binding, in the order given: the binding number, the stages, the type
    and the size of the array. Two lists of bindings with the same
    numbers have the same layout; see 'isLayoutCompatible'.

    Qt's own words: https://doc.qt.io/qt-6/qrhishaderresourcebinding.html

    Parameters
    ----------

    bindings : Iterable[QRhiShaderResourceBinding]
      A list, a tuple, a generator or any other iterable of Python, holding
      QRhiShaderResourceBinding objects and nothing else. An empty one
      gives an empty list.

    Returns
    -------

    QList['quint32']
      A new cute list of the numbers Qt wrote. Python owns it.

    Raises
    ------

    TypeException
      'bindings' is no iterable, or holds something that is no
      QRhiShaderResourceBinding. Nothing reaches C++ then. What the
      iterable raises by itself while it is gone through is raised as it
      is.
    """
    from ..QtCore import QList
    try:
      given = iter(bindings)
    except TypeError as typeError:
      raise TypeException('bindings', bindings, Iterable) from typeError
    #  Gone through outside the 'try': a TypeError raised inside a
    #  generator of the program is its own, and not a wrong argument.
    items = [*given]
    for index, item in enumerate(items):
      if not isinstance(item, QRhiShaderResourceBinding):
        name = 'bindings[%d]' % index
        raise TypeException(name, item, QRhiShaderResourceBinding)
    addresses = [CuteMixin._valueOf(item) for item in items]
    array = (ctypes.c_void_p * len(items))(*addresses)
    address = Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_serialize_layout_description',
        ctypes.addressof(array), len(items),
    )
    return QList['quint32']._cuteOwning(address)
