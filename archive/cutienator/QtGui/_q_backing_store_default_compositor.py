"""
QBackingStoreDefaultCompositor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qbackingstoredefaultcompositor_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QBackingStoreDefaultCompositor to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals
from . import QPlatformBackingStore, QRhiSampler

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QPoint
  from . import QImage, QPlatformTextureList, QRegion, QRhi
  from . import QRhiRenderPassDescriptor, QRhiResourceUpdateBatch
  from . import QRhiSwapChain, QRhiTexture, QWindow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QImage = WAIT['QImage']
  QPlatformTextureList = WAIT['QPlatformTextureList']
  QPoint = WAIT['QPoint']
  QRegion = WAIT['QRegion']
  QRhi = WAIT['QRhi']
  QRhiRenderPassDescriptor = WAIT['QRhiRenderPassDescriptor']
  QRhiResourceUpdateBatch = WAIT['QRhiResourceUpdateBatch']
  QRhiSwapChain = WAIT['QRhiSwapChain']
  QRhiTexture = WAIT['QRhiTexture']
  QWindow = WAIT['QWindow']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBackingStoreDefaultCompositor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBackingStoreDefaultCompositor: a plain Python object
  standing in front of one C++ QBackingStoreDefaultCompositor.

  What exists
  -----------

  Every function of Qt's QBackingStoreDefaultCompositor that has a ritual and
  that Python can call so far, 6 names in all: 'reset', 'toTexture', 'flush',
  'ensureResources', 'createPerQuadData', 'updatePerQuadData'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QBackingStoreDefaultCompositor that Python can read are attributes, 2 in
  all: 'm_rhi', 'm_widgetQuadData'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QBackingStoreDefaultCompositor::~QBackingStoreDefaultCompositor()':
    the destructor: Python never removes a C++
    QBackingStoreDefaultCompositor.
  - Qt's 'void QBackingStoreDefaultCompositor::updateUniforms(PerQuadData *d,
    QRhiResourceUpdateBatch *resourceUpdates, const QMatrix4x4 &target, const
    QMatrix3x3 &source, UpdateUniformOptions options)': names 'QMatrix3x3',
    which has no cute class yet.

  What to expect
  --------------

  - The C++ QBackingStoreDefaultCompositor is created at the first use, not
    by 'QBackingStoreDefaultCompositor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QBackingStoreDefaultCompositor.
  - Each name of Qt's QBackingStoreDefaultCompositor that has no cute
    function yet, 'updateUniforms', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QBackingStoreDefaultCompositor, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class UpdateQuadDataOption(CuteFlags):
    """
    The flags enum 'QBackingStoreDefaultCompositor::UpdateQuadDataOption' of
    Qt, with the 1 names Qt gives in it. Qt names the type of its
    combinations 'QBackingStoreDefaultCompositor::UpdateQuadDataOptions'.
    """

    NeedsLinearFiltering = 0x1

  UpdateQuadDataOptions = UpdateQuadDataOption

  class UpdateUniformOption(CuteFlags):
    """
    The flags enum 'QBackingStoreDefaultCompositor::UpdateUniformOption' of
    Qt, with the 2 names Qt gives in it. Qt names the type of its
    combinations 'QBackingStoreDefaultCompositor::UpdateUniformOptions'.
    """

    NeedsRedBlueSwap = 0x1
    NeedsAlphaRotate = 0x2

  UpdateUniformOptions = UpdateUniformOption

  #  The classes Qt writes inside QBackingStoreDefaultCompositor, each a
  #  class in here as in C++.

  class PerQuadData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QBackingStoreDefaultCompositor::PerQuadData: a
    plain Python object standing in front of one C++
    QBackingStoreDefaultCompositor::PerQuadData.

    C++ hands a QBackingStoreDefaultCompositor::PerQuadData around as a copy,
    so every C++ QBackingStoreDefaultCompositor::PerQuadData behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QBackingStoreDefaultCompositor::PerQuadData that
    has a ritual and that Python can call so far, 2 names in all: 'isValid',
    'reset'. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QBackingStoreDefaultCompositor::PerQuadData that Python
    can read are attributes, 6 in all: 'ubuf', 'srb', 'srbExtra',
    'lastUsedTexture', 'lastUsedTextureExtra', 'lastUsedFilter'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QBackingStoreDefaultCompositor::PerQuadData::~PerQuadData()': the
      destructor: Python removes its C++
      QBackingStoreDefaultCompositor::PerQuadData by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QBackingStoreDefaultCompositor::PerQuadData is created at the
      first use, not by 'QBackingStoreDefaultCompositor::PerQuadData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QBackingStoreDefaultCompositor::PerQuadData back
      gives a copy the ritual made for Python, in a new cute
      QBackingStoreDefaultCompositor::PerQuadData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QBackingStoreDefaultCompositor::PerQuadData'

    #  Qt's '~QBackingStoreDefaultCompositor::PerQuadData()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QBackingStoreDefaultCompositor::PerQuadData behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN30QBackingStoreDefaultCompositor11PerQuadDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QBackingStoreDefaultCompositor::PerQuadData,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    ubuf = Field()
    srb = Field()
    srbExtra = Field()
    lastUsedTexture = Field()
    lastUsedTextureExtra = Field()
    lastUsedFilter = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @ubuf.GET
    def _getUbuf(self) -> Optional[QRhiBuffer]:
      """
      Reads Qt's data member 'QRhiBuffer *
      QBackingStoreDefaultCompositor::PerQuadData::ubuf'.
      """
      #  reads the data member QRhiBuffer *
      #      QBackingStoreDefaultCompositor::PerQuadData::ubuf
      address = self.uglySide.call(
          'ritual_get_30QBackingStoreDefaultCompositor11PerQuadData4ubuf',
      )
      from . import QRhiBuffer
      return QRhiBuffer._cuteAt(address)

    @srb.GET
    def _getSrb(self) -> Optional[QRhiShaderResourceBindings]:
      """
      Reads Qt's data member 'QRhiShaderResourceBindings *
      QBackingStoreDefaultCompositor::PerQuadData::srb'.
      """
      #  reads the data member QRhiShaderResourceBindings *
      #      QBackingStoreDefaultCompositor::PerQuadData::srb
      address = self.uglySide.call(
          'ritual_get_30QBackingStoreDefaultCompositor11PerQuadData3srb',
      )
      from . import QRhiShaderResourceBindings
      return QRhiShaderResourceBindings._cuteAt(address)

    @srbExtra.GET
    def _getSrbExtra(self) -> Optional[QRhiShaderResourceBindings]:
      """
      Reads Qt's data member 'QRhiShaderResourceBindings *
      QBackingStoreDefaultCompositor::PerQuadData::srbExtra'.
      """
      #  reads the data member QRhiShaderResourceBindings *
      #      QBackingStoreDefaultCompositor::PerQuadData::srbExtra
      address = self.uglySide.call(
          'ritual_get_30QBackingStoreDefaultCompositor11PerQuadData8srbExtr'
          'a',
      )
      from . import QRhiShaderResourceBindings
      return QRhiShaderResourceBindings._cuteAt(address)

    @lastUsedTexture.GET
    def _getLastUsedTexture(self) -> Optional[QRhiTexture]:
      """
      Reads Qt's data member 'QRhiTexture *
      QBackingStoreDefaultCompositor::PerQuadData::lastUsedTexture'.
      """
      #  reads the data member QRhiTexture *
      #      QBackingStoreDefaultCompositor::PerQuadData::lastUsedTexture
      address = self.uglySide.call(
          'ritual_get_30QBackingStoreDefaultCompositor11PerQuadData15lastUs'
          'edTexture',
      )
      from . import QRhiTexture
      return QRhiTexture._cuteAt(address)

    @lastUsedTextureExtra.GET
    def _getLastUsedTextureExtra(self) -> Optional[QRhiTexture]:
      """
      Reads Qt's data member 'QRhiTexture *
      QBackingStoreDefaultCompositor::PerQuadData::lastUsedTextureExtra'.
      """
      #  reads the data member QRhiTexture *
      #      QBackingStoreDefaultCompositor::PerQuadData::
      #      lastUsedTextureExtra
      address = self.uglySide.call(
          'ritual_get_30QBackingStoreDefaultCompositor11PerQuadData20lastUs'
          'edTextureExtra',
      )
      from . import QRhiTexture
      return QRhiTexture._cuteAt(address)

    @lastUsedFilter.GET
    def _getLastUsedFilter(self) -> QRhiSampler.Filter:
      """
      Reads Qt's data member 'QRhiSampler::Filter
      QBackingStoreDefaultCompositor::PerQuadData::lastUsedFilter'.
      """
      #  reads the data member QRhiSampler::Filter
      #      QBackingStoreDefaultCompositor::PerQuadData::lastUsedFilter
      return QRhiSampler.Filter(self.uglySide.call(
          'ritual_get_30QBackingStoreDefaultCompositor11PerQuadData14lastUs'
          'edFilter',
      ))

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool QBackingStoreDefaultCompositor::PerQuadData::isValid()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qbackingstoredefaultcompositor-perquaddata.html
      """
      #  bool QBackingStoreDefaultCompositor::PerQuadData::isValid() const
      return self.uglySide.call(
          'ritual_ZNK30QBackingStoreDefaultCompositor11PerQuadData7isValidE'
          'v',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @ubuf.SET
    def _setUbuf(self, value: QRhiBuffer) -> None:
      """
      Writes Qt's data member 'QRhiBuffer *
      QBackingStoreDefaultCompositor::PerQuadData::ubuf'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QRhiBuffer
      if not isinstance(value, (QRhiBuffer, NoneType)):
        raise TypeException('ubuf', value, QRhiBuffer, NoneType)
      #  writes the data member QRhiBuffer *
      #      QBackingStoreDefaultCompositor::PerQuadData::ubuf
      self.uglySide.call(
          'ritual_set_30QBackingStoreDefaultCompositor11PerQuadData4ubuf',
          self._addressOf(value),
      )

    @srb.SET
    def _setSrb(self, value: QRhiShaderResourceBindings) -> None:
      """
      Writes Qt's data member 'QRhiShaderResourceBindings *
      QBackingStoreDefaultCompositor::PerQuadData::srb'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QRhiShaderResourceBindings
      if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
        raise TypeException(
            'srb', value, QRhiShaderResourceBindings, NoneType)
      #  writes the data member QRhiShaderResourceBindings *
      #      QBackingStoreDefaultCompositor::PerQuadData::srb
      self.uglySide.call(
          'ritual_set_30QBackingStoreDefaultCompositor11PerQuadData3srb',
          self._addressOf(value),
      )

    @srbExtra.SET
    def _setSrbExtra(self, value: QRhiShaderResourceBindings) -> None:
      """
      Writes Qt's data member 'QRhiShaderResourceBindings *
      QBackingStoreDefaultCompositor::PerQuadData::srbExtra'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from . import QRhiShaderResourceBindings
      if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
        raise TypeException(
            'srbExtra', value, QRhiShaderResourceBindings, NoneType)
      #  writes the data member QRhiShaderResourceBindings *
      #      QBackingStoreDefaultCompositor::PerQuadData::srbExtra
      self.uglySide.call(
          'ritual_set_30QBackingStoreDefaultCompositor11PerQuadData8srbExtr'
          'a',
          self._addressOf(value),
      )

    @lastUsedTexture.SET
    def _setLastUsedTexture(self, value: QRhiTexture) -> None:
      """
      Writes Qt's data member 'QRhiTexture *
      QBackingStoreDefaultCompositor::PerQuadData::lastUsedTexture'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from . import QRhiTexture
      if not isinstance(value, (QRhiTexture, NoneType)):
        raise TypeException('lastUsedTexture', value, QRhiTexture, NoneType)
      #  writes the data member QRhiTexture *
      #      QBackingStoreDefaultCompositor::PerQuadData::lastUsedTexture
      self.uglySide.call(
          'ritual_set_30QBackingStoreDefaultCompositor11PerQuadData15lastUs'
          'edTexture',
          self._addressOf(value),
      )

    @lastUsedTextureExtra.SET
    def _setLastUsedTextureExtra(self, value: QRhiTexture) -> None:
      """
      Writes Qt's data member 'QRhiTexture *
      QBackingStoreDefaultCompositor::PerQuadData::lastUsedTextureExtra'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QRhiTexture
      if not isinstance(value, (QRhiTexture, NoneType)):
        raise TypeException(
            'lastUsedTextureExtra', value, QRhiTexture, NoneType)
      #  writes the data member QRhiTexture *
      #      QBackingStoreDefaultCompositor::PerQuadData::
      #      lastUsedTextureExtra
      self.uglySide.call(
          'ritual_set_30QBackingStoreDefaultCompositor11PerQuadData20lastUs'
          'edTextureExtra',
          self._addressOf(value),
      )

    @lastUsedFilter.SET
    def _setLastUsedFilter(self, value: QRhiSampler.Filter) -> None:
      """
      Writes Qt's data member 'QRhiSampler::Filter
      QBackingStoreDefaultCompositor::PerQuadData::lastUsedFilter'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QRhiSampler.Filter):
        raise TypeException('lastUsedFilter', value, QRhiSampler.Filter)
      #  writes the data member QRhiSampler::Filter
      #      QBackingStoreDefaultCompositor::PerQuadData::lastUsedFilter
      self.uglySide.call(
          'ritual_set_30QBackingStoreDefaultCompositor11PerQuadData14lastUs'
          'edFilter',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PerQuadData:
      """
      Gives a new QBackingStoreDefaultCompositor::PerQuadData made by Qt's
      copy constructor: a C++ QBackingStoreDefaultCompositor::PerQuadData of
      its own, which Python owns, holding what this one holds.
      """
      return QBackingStoreDefaultCompositor.PerQuadData(self)

    def __deepcopy__(self, memo: dict) -> PerQuadData:
      """As '__copy__': C++ copies a QBackingStoreDefaultCompositor::PerQuadData whole."""
      return QBackingStoreDefaultCompositor.PerQuadData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QBackingStoreDefaultCompositor::PerQuadData::PerQuadData()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qbackingstoredefaultcompositor-perquaddata.html
      """
      #  QBackingStoreDefaultCompositor::PerQuadData::PerQuadData()
      self._noteCreation(
          QBackingStoreDefaultCompositor.PerQuadData,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN30QBackingStoreDefaultCompositor11PerQuadDataC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QBackingStoreDefaultCompositor.PerQuadData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QBackingStoreDefaultCompositor::PerQuadData::PerQuadData(const
      QBackingStoreDefaultCompositor::PerQuadData &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qbackingstoredefaultcompositor-perquaddata.html

      Parameters
      ----------

      other : QBackingStoreDefaultCompositor.PerQuadData
        Passed on as a value: Qt reads the C++
        QBackingStoreDefaultCompositor::PerQuadData, which stays Python's
        own.
      """
      #  QBackingStoreDefaultCompositor::PerQuadData::PerQuadData(const
      #      QBackingStoreDefaultCompositor::PerQuadData &other)
      self._noteCreation(
          QBackingStoreDefaultCompositor.PerQuadData,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN30QBackingStoreDefaultCompositor11PerQuadDataC1ERKS'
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

    def reset(self) -> None:
      """
      Calls Qt's 'void QBackingStoreDefaultCompositor::PerQuadData::reset()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qbackingstoredefaultcompositor-perquaddata.html
      """
      #  void QBackingStoreDefaultCompositor::PerQuadData::reset()
      self.uglySide.call(
          'ritual_ZN30QBackingStoreDefaultCompositor11PerQuadData5resetEv',
      )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBackingStoreDefaultCompositor'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBackingStoreDefaultCompositor, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_rhi = Field()
  m_widgetQuadData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rhi.GET
  def _getM_rhi(self) -> Optional[QRhi]:
    """
    Reads Qt's data member 'QRhi * QBackingStoreDefaultCompositor::m_rhi'.
    """
    #  reads the data member QRhi * QBackingStoreDefaultCompositor::m_rhi
    address = self.uglySide.call(
        'ritual_get_30QBackingStoreDefaultCompositor5m_rhi',
    )
    from . import QRhi
    return QRhi._cuteAt(address)

  @m_widgetQuadData.GET
  def _getM_widgetQuadData(self) -> PerQuadData:
    """
    Reads Qt's data member 'QBackingStoreDefaultCompositor::PerQuadData
    QBackingStoreDefaultCompositor::m_widgetQuadData' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QBackingStoreDefaultCompositor. It keeps this object alive while it is
    held.
    """
    #  reads the data member PerQuadData
    #      QBackingStoreDefaultCompositor::m_widgetQuadData
    address = self.uglySide.call(
        'ritual_get_30QBackingStoreDefaultCompositor16m_widgetQuadData',
    )
    return QBackingStoreDefaultCompositor.PerQuadData._cuteInside(address, self)

  @overload(
      QPlatformBackingStore, QRhi, QRhiResourceUpdateBatch, QRegion, int,
  )
  @overload(
      QPlatformBackingStore, QRhi, QRhiResourceUpdateBatch, QRegion,
      NoneType,
  )
  @overload(QPlatformBackingStore, QRhi, NoneType, QRegion, int)
  @overload(QPlatformBackingStore, QRhi, NoneType, QRegion, NoneType)
  @overload(
      QPlatformBackingStore, NoneType, QRhiResourceUpdateBatch, QRegion, int,
  )
  @overload(
      QPlatformBackingStore, NoneType, QRhiResourceUpdateBatch, QRegion,
      NoneType,
  )
  @overload(QPlatformBackingStore, NoneType, NoneType, QRegion, int)
  @overload(QPlatformBackingStore, NoneType, NoneType, QRegion, NoneType)
  @overload(NoneType, QRhi, QRhiResourceUpdateBatch, QRegion, int)
  @overload(NoneType, QRhi, QRhiResourceUpdateBatch, QRegion, NoneType)
  @overload(NoneType, QRhi, NoneType, QRegion, int)
  @overload(NoneType, QRhi, NoneType, QRegion, NoneType)
  @overload(NoneType, NoneType, QRhiResourceUpdateBatch, QRegion, int)
  @overload(NoneType, NoneType, QRhiResourceUpdateBatch, QRegion, NoneType)
  @overload(NoneType, NoneType, NoneType, QRegion, int)
  @overload(NoneType, NoneType, NoneType, QRegion, NoneType)
  def toTexture(
      self,
      backingStore: Optional[QPlatformBackingStore],
      rhi: Optional[QRhi],
      resourceUpdates: Optional[QRhiResourceUpdateBatch],
      dirtyRegion: QRegion,
      flags: Optional[int],
  ) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QBackingStoreDefaultCompositor::toTexture(const
    QPlatformBackingStore *backingStore, QRhi *rhi, QRhiResourceUpdateBatch
    *resourceUpdates, const QRegion &dirtyRegion,
    QPlatformBackingStore::TextureFlags *flags) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbackingstoredefaultcompositor.html#toTexture

    Parameters
    ----------

    backingStore : Optional[QPlatformBackingStore]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rhi : Optional[QRhi]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    resourceUpdates : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    dirtyRegion : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.

    flags : Optional[int]
      The address of a 'QPlatformBackingStore::TextureFlags', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QBackingStoreDefaultCompositor::toTexture(const
    #      QPlatformBackingStore *backingStore, QRhi *rhi,
    #      QRhiResourceUpdateBatch *resourceUpdates, const QRegion
    #      &dirtyRegion, QPlatformBackingStore::TextureFlags *flags) const
    address = self.uglySide.call(
        'ritual_ZNK30QBackingStoreDefaultCompositor9toTextureEPK21QPlatform'
        'BackingStoreP4QRhiP23QRhiResourceUpdateBatchRK7QRegionP6QFlagsINS0'
        '_11TextureFlagEE',
        self._addressOf(backingStore), self._addressOf(rhi),
        self._addressOf(resourceUpdates), self._valueOf(dirtyRegion), flags,
    )
    from . import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @overload(QImage, QRhi, QRhiResourceUpdateBatch, QRegion, int)
  @overload(QImage, QRhi, QRhiResourceUpdateBatch, QRegion, NoneType)
  @overload(QImage, QRhi, NoneType, QRegion, int)
  @overload(QImage, QRhi, NoneType, QRegion, NoneType)
  @overload(QImage, NoneType, QRhiResourceUpdateBatch, QRegion, int)
  @overload(QImage, NoneType, QRhiResourceUpdateBatch, QRegion, NoneType)
  @overload(QImage, NoneType, NoneType, QRegion, int)
  @overload(QImage, NoneType, NoneType, QRegion, NoneType)
  def toTexture(
      self,
      image: QImage,
      rhi: Optional[QRhi],
      resourceUpdates: Optional[QRhiResourceUpdateBatch],
      dirtyRegion: QRegion,
      flags: Optional[int],
  ) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QBackingStoreDefaultCompositor::toTexture(const
    QImage &image, QRhi *rhi, QRhiResourceUpdateBatch *resourceUpdates, const
    QRegion &dirtyRegion, QPlatformBackingStore::TextureFlags *flags) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbackingstoredefaultcompositor.html#toTexture

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    rhi : Optional[QRhi]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    resourceUpdates : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    dirtyRegion : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.

    flags : Optional[int]
      The address of a 'QPlatformBackingStore::TextureFlags', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QBackingStoreDefaultCompositor::toTexture(const QImage
    #      &image, QRhi *rhi, QRhiResourceUpdateBatch *resourceUpdates, const
    #      QRegion &dirtyRegion, QPlatformBackingStore::TextureFlags *flags)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK30QBackingStoreDefaultCompositor9toTextureERK6QImageP4QR'
        'hiP23QRhiResourceUpdateBatchRK7QRegionP6QFlagsIN21QPlatformBacking'
        'Store11TextureFlagEE',
        self._valueOf(image), self._addressOf(rhi),
        self._addressOf(resourceUpdates), self._valueOf(dirtyRegion), flags,
    )
    from . import QRhiTexture
    return QRhiTexture._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rhi.SET
  def _setM_rhi(self, value: QRhi) -> None:
    """
    Writes Qt's data member 'QRhi * QBackingStoreDefaultCompositor::m_rhi'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QRhi
    if not isinstance(value, (QRhi, NoneType)):
      raise TypeException('m_rhi', value, QRhi, NoneType)
    #  writes the data member QRhi * QBackingStoreDefaultCompositor::m_rhi
    self.uglySide.call(
        'ritual_set_30QBackingStoreDefaultCompositor5m_rhi',
        self._addressOf(value),
    )

  @m_widgetQuadData.SET
  def _setM_widgetQuadData(self, value: PerQuadData) -> None:
    """
    Writes Qt's data member 'QBackingStoreDefaultCompositor::PerQuadData
    QBackingStoreDefaultCompositor::m_widgetQuadData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QBackingStoreDefaultCompositor.PerQuadData):
      raise TypeException(
          'm_widgetQuadData', value, QBackingStoreDefaultCompositor.PerQuadData)
    #  writes the data member PerQuadData
    #      QBackingStoreDefaultCompositor::m_widgetQuadData
    self.uglySide.call(
        'ritual_set_30QBackingStoreDefaultCompositor16m_widgetQuadData',
        self._valueOf(value),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QBackingStoreDefaultCompositor::QBackingStoreDefaultCompositor()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbackingstoredefaultcompositor.html
    """
    #  QBackingStoreDefaultCompositor::QBackingStoreDefaultCompositor()
    self._noteCreation(
        QBackingStoreDefaultCompositor, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN30QBackingStoreDefaultCompositorC1Ev',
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

  def reset(self) -> None:
    """
    Calls Qt's 'void QBackingStoreDefaultCompositor::reset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbackingstoredefaultcompositor.html#reset
    """
    #  void QBackingStoreDefaultCompositor::reset()
    self.uglySide.call('ritual_ZN30QBackingStoreDefaultCompositor5resetEv')

  @overload(
      QPlatformBackingStore, QRhi, QRhiSwapChain, QWindow, float, QRegion,
      QPoint, QPlatformTextureList, bool, float,
  )
  @overload(
      QPlatformBackingStore, QRhi, QRhiSwapChain, QWindow, float, QRegion,
      QPoint, NoneType, bool, float,
  )
  @overload(
      QPlatformBackingStore, QRhi, QRhiSwapChain, NoneType, float, QRegion,
      QPoint, QPlatformTextureList, bool, float,
  )
  @overload(
      QPlatformBackingStore, QRhi, QRhiSwapChain, NoneType, float, QRegion,
      QPoint, NoneType, bool, float,
  )
  @overload(
      QPlatformBackingStore, QRhi, NoneType, QWindow, float, QRegion, QPoint,
      QPlatformTextureList, bool, float,
  )
  @overload(
      QPlatformBackingStore, QRhi, NoneType, QWindow, float, QRegion, QPoint,
      NoneType, bool, float,
  )
  @overload(
      QPlatformBackingStore, QRhi, NoneType, NoneType, float, QRegion,
      QPoint, QPlatformTextureList, bool, float,
  )
  @overload(
      QPlatformBackingStore, QRhi, NoneType, NoneType, float, QRegion,
      QPoint, NoneType, bool, float,
  )
  @overload(
      QPlatformBackingStore, NoneType, QRhiSwapChain, QWindow, float,
      QRegion, QPoint, QPlatformTextureList, bool, float,
  )
  @overload(
      QPlatformBackingStore, NoneType, QRhiSwapChain, QWindow, float,
      QRegion, QPoint, NoneType, bool, float,
  )
  @overload(
      QPlatformBackingStore, NoneType, QRhiSwapChain, NoneType, float,
      QRegion, QPoint, QPlatformTextureList, bool, float,
  )
  @overload(
      QPlatformBackingStore, NoneType, QRhiSwapChain, NoneType, float,
      QRegion, QPoint, NoneType, bool, float,
  )
  @overload(
      QPlatformBackingStore, NoneType, NoneType, QWindow, float, QRegion,
      QPoint, QPlatformTextureList, bool, float,
  )
  @overload(
      QPlatformBackingStore, NoneType, NoneType, QWindow, float, QRegion,
      QPoint, NoneType, bool, float,
  )
  @overload(
      QPlatformBackingStore, NoneType, NoneType, NoneType, float, QRegion,
      QPoint, QPlatformTextureList, bool, float,
  )
  @overload(
      QPlatformBackingStore, NoneType, NoneType, NoneType, float, QRegion,
      QPoint, NoneType, bool, float,
  )
  @overload(
      NoneType, QRhi, QRhiSwapChain, QWindow, float, QRegion, QPoint,
      QPlatformTextureList, bool, float,
  )
  @overload(
      NoneType, QRhi, QRhiSwapChain, QWindow, float, QRegion, QPoint,
      NoneType, bool, float,
  )
  @overload(
      NoneType, QRhi, QRhiSwapChain, NoneType, float, QRegion, QPoint,
      QPlatformTextureList, bool, float,
  )
  @overload(
      NoneType, QRhi, QRhiSwapChain, NoneType, float, QRegion, QPoint,
      NoneType, bool, float,
  )
  @overload(
      NoneType, QRhi, NoneType, QWindow, float, QRegion, QPoint,
      QPlatformTextureList, bool, float,
  )
  @overload(
      NoneType, QRhi, NoneType, QWindow, float, QRegion, QPoint, NoneType,
      bool, float,
  )
  @overload(
      NoneType, QRhi, NoneType, NoneType, float, QRegion, QPoint,
      QPlatformTextureList, bool, float,
  )
  @overload(
      NoneType, QRhi, NoneType, NoneType, float, QRegion, QPoint, NoneType,
      bool, float,
  )
  @overload(
      NoneType, NoneType, QRhiSwapChain, QWindow, float, QRegion, QPoint,
      QPlatformTextureList, bool, float,
  )
  @overload(
      NoneType, NoneType, QRhiSwapChain, QWindow, float, QRegion, QPoint,
      NoneType, bool, float,
  )
  @overload(
      NoneType, NoneType, QRhiSwapChain, NoneType, float, QRegion, QPoint,
      QPlatformTextureList, bool, float,
  )
  @overload(
      NoneType, NoneType, QRhiSwapChain, NoneType, float, QRegion, QPoint,
      NoneType, bool, float,
  )
  @overload(
      NoneType, NoneType, NoneType, QWindow, float, QRegion, QPoint,
      QPlatformTextureList, bool, float,
  )
  @overload(
      NoneType, NoneType, NoneType, QWindow, float, QRegion, QPoint,
      NoneType, bool, float,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, float, QRegion, QPoint,
      QPlatformTextureList, bool, float,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, float, QRegion, QPoint,
      NoneType, bool, float,
  )
  def flush(
      self,
      backingStore: Optional[QPlatformBackingStore],
      rhi: Optional[QRhi],
      swapchain: Optional[QRhiSwapChain],
      window: Optional[QWindow],
      sourceDevicePixelRatio: float,
      region: QRegion,
      offset: QPoint,
      textures: Optional[QPlatformTextureList],
      translucentBackground: bool,
      sourceTransformFactor: float,
  ) -> QPlatformBackingStore.FlushResult:
    """
    Calls Qt's 'QPlatformBackingStore::FlushResult
    QBackingStoreDefaultCompositor::flush(QPlatformBackingStore
    *backingStore, QRhi *rhi, QRhiSwapChain *swapchain, QWindow *window,
    qreal sourceDevicePixelRatio, const QRegion &region, const QPoint
    &offset, QPlatformTextureList *textures, bool translucentBackground,
    qreal sourceTransformFactor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbackingstoredefaultcompositor.html#flush

    Parameters
    ----------

    backingStore : Optional[QPlatformBackingStore]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rhi : Optional[QRhi]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    swapchain : Optional[QRhiSwapChain]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    sourceDevicePixelRatio : float
      Passed on as it is.

    region : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.

    offset : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    textures : Optional[QPlatformTextureList]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    translucentBackground : bool
      Passed on as it is.

    sourceTransformFactor : float
      Passed on as it is.

    Returns
    -------

    QPlatformBackingStore.FlushResult
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QPlatformBackingStore.FlushResult(number)' gives.
    """
    #  QPlatformBackingStore::FlushResult
    #      QBackingStoreDefaultCompositor::flush(QPlatformBackingStore
    #      *backingStore, QRhi *rhi, QRhiSwapChain *swapchain, QWindow
    #      *window, qreal sourceDevicePixelRatio, const QRegion &region,
    #      const QPoint &offset, QPlatformTextureList *textures, bool
    #      translucentBackground, qreal sourceTransformFactor)
    return QPlatformBackingStore.FlushResult(self.uglySide.call(
        'ritual_ZN30QBackingStoreDefaultCompositor5flushEP21QPlatformBackin'
        'gStoreP4QRhiP13QRhiSwapChainP7QWindowdRK7QRegionRK6QPointP20QPlatf'
        'ormTextureListbd',
        self._addressOf(backingStore), self._addressOf(rhi),
        self._addressOf(swapchain), self._addressOf(window),
        sourceDevicePixelRatio, self._valueOf(region), self._valueOf(offset),
        self._addressOf(textures), translucentBackground,
        sourceTransformFactor,
    ))

  @overload(QRhiResourceUpdateBatch, QRhiRenderPassDescriptor)
  @overload(QRhiResourceUpdateBatch, NoneType)
  @overload(NoneType, QRhiRenderPassDescriptor)
  @overload(NoneType, NoneType)
  def ensureResources(
      self,
      resourceUpdates: Optional[QRhiResourceUpdateBatch],
      rpDesc: Optional[QRhiRenderPassDescriptor],
  ) -> None:
    """
    Calls Qt's 'void
    QBackingStoreDefaultCompositor::ensureResources(QRhiResourceUpdateBatch
    *resourceUpdates, QRhiRenderPassDescriptor *rpDesc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbackingstoredefaultcompositor.html

    Parameters
    ----------

    resourceUpdates : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rpDesc : Optional[QRhiRenderPassDescriptor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QBackingStoreDefaultCompositor::ensureResources(
    #      QRhiResourceUpdateBatch *resourceUpdates, QRhiRenderPassDescriptor
    #      *rpDesc)
    self.uglySide.call(
        'ritual_ZN30QBackingStoreDefaultCompositor15ensureResourcesEP23QRhi'
        'ResourceUpdateBatchP24QRhiRenderPassDescriptor',
        self._addressOf(resourceUpdates), self._addressOf(rpDesc),
    )

  @overload(QRhiTexture)
  @overload(NoneType)
  @overload(QRhiTexture, QRhiTexture)
  @overload(QRhiTexture, NoneType)
  @overload(NoneType, QRhiTexture)
  @overload(NoneType, NoneType)
  def createPerQuadData(
      self,
      texture: Optional[QRhiTexture],
      textureExtra: Optional[QRhiTexture] = None,
  ) -> PerQuadData:
    """
    Calls Qt's 'PerQuadData
    QBackingStoreDefaultCompositor::createPerQuadData(QRhiTexture *texture,
    QRhiTexture *textureExtra)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbackingstoredefaultcompositor.html

    Parameters
    ----------

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    textureExtra : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    PerQuadData
      A new cute QBackingStoreDefaultCompositor::PerQuadData around the copy
      Qt gave back. Python owns it.
    """
    #  PerQuadData
    #      QBackingStoreDefaultCompositor::createPerQuadData(QRhiTexture
    #      *texture, QRhiTexture *textureExtra)
    address = self.uglySide.call(
        'ritual_ZN30QBackingStoreDefaultCompositor17createPerQuadDataEP11QR'
        'hiTextureS1_',
        self._addressOf(texture), self._addressOf(textureExtra),
    )
    return QBackingStoreDefaultCompositor.PerQuadData._cuteOwning(address)

  @overload(PerQuadData, QRhiTexture)
  @overload(PerQuadData, NoneType)
  @overload(NoneType, QRhiTexture)
  @overload(NoneType, NoneType)
  @overload(PerQuadData, QRhiTexture, QRhiTexture)
  @overload(PerQuadData, QRhiTexture, NoneType)
  @overload(PerQuadData, NoneType, QRhiTexture)
  @overload(PerQuadData, NoneType, NoneType)
  @overload(NoneType, QRhiTexture, QRhiTexture)
  @overload(NoneType, QRhiTexture, NoneType)
  @overload(NoneType, NoneType, QRhiTexture)
  @overload(NoneType, NoneType, NoneType)
  @overload(PerQuadData, QRhiTexture, QRhiTexture, UpdateQuadDataOptions)
  @overload(PerQuadData, QRhiTexture, NoneType, UpdateQuadDataOptions)
  @overload(PerQuadData, NoneType, QRhiTexture, UpdateQuadDataOptions)
  @overload(PerQuadData, NoneType, NoneType, UpdateQuadDataOptions)
  @overload(NoneType, QRhiTexture, QRhiTexture, UpdateQuadDataOptions)
  @overload(NoneType, QRhiTexture, NoneType, UpdateQuadDataOptions)
  @overload(NoneType, NoneType, QRhiTexture, UpdateQuadDataOptions)
  @overload(NoneType, NoneType, NoneType, UpdateQuadDataOptions)
  def updatePerQuadData(
      self,
      d: Optional[PerQuadData],
      texture: Optional[QRhiTexture],
      textureExtra: Optional[QRhiTexture] = None,
      options: UpdateQuadDataOptions = UpdateQuadDataOptions(),
  ) -> None:
    """
    Calls Qt's 'void
    QBackingStoreDefaultCompositor::updatePerQuadData(PerQuadData *d,
    QRhiTexture *texture, QRhiTexture *textureExtra, UpdateQuadDataOptions
    options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbackingstoredefaultcompositor.html

    Parameters
    ----------

    d : Optional[PerQuadData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    textureExtra : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    options : UpdateQuadDataOptions
      Passed on as its number. May be left out, as in Qt: it is then
      UpdateQuadDataOptions().
    """
    #  void QBackingStoreDefaultCompositor::updatePerQuadData(PerQuadData *d,
    #      QRhiTexture *texture, QRhiTexture *textureExtra,
    #      UpdateQuadDataOptions options)
    self.uglySide.call(
        'ritual_ZN30QBackingStoreDefaultCompositor17updatePerQuadDataEPNS_1'
        '1PerQuadDataEP11QRhiTextureS3_6QFlagsINS_20UpdateQuadDataOptionEE',
        self._addressOf(d), self._addressOf(texture),
        self._addressOf(textureExtra), options.value,
    )

  @staticmethod
  def updateUniforms(*__, **_) -> Never:
    """
    Qt's 'void QBackingStoreDefaultCompositor::updateUniforms(PerQuadData *d,
    QRhiResourceUpdateBatch *resourceUpdates, const QMatrix4x4 &target, const
    QMatrix3x3 &source, UpdateUniformOptions options)': names 'QMatrix3x3',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QBackingStoreDefaultCompositor.updateUniforms' has no cute "
        "function yet. Qt's 'void "
        "QBackingStoreDefaultCompositor::updateUniforms(PerQuadData *d, "
        "QRhiResourceUpdateBatch *resourceUpdates, const QMatrix4x4 "
        "&target, const QMatrix3x3 &source, UpdateUniformOptions options)': "
        "names 'QMatrix3x3', which has no cute class yet.")
