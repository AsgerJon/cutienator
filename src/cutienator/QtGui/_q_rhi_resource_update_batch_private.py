"""
QRhiResourceUpdateBatchPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhi_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QRhiResourceUpdateBatchPrivate to be private: it declares the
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

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray
  from . import QRhiBuffer, QRhiReadbackDescription, QRhiReadbackResult
  from . import QRhiResourceUpdateBatch, QRhiTexture
  from . import QRhiTextureCopyDescription, QRhiTextureUploadDescription
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiResourceUpdateBatch = WAIT['QRhiResourceUpdateBatch']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRhiResourceUpdateBatchPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiResourceUpdateBatchPrivate: a plain Python object
  standing in front of one C++ QRhiResourceUpdateBatchPrivate.

  C++ hands a QRhiResourceUpdateBatchPrivate around as a copy, so every C++
  QRhiResourceUpdateBatchPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QRhiResourceUpdateBatchPrivate that has a ritual and
  that Python can call so far, 5 names in all: 'free', 'merge',
  'hasOptimalCapacity', 'trimOpLists', 'get'. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's
  QRhiResourceUpdateBatchPrivate that Python can read are attributes, 5 in
  all: 'activeBufferOpCount', 'activeTextureOpCount', 'q', 'rhi',
  'poolIndex'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiResourceUpdateBatchPrivate::~QRhiResourceUpdateBatchPrivate()':
    the destructor: Python removes its C++ QRhiResourceUpdateBatchPrivate by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QRhiResourceUpdateBatchPrivate is created at the first use, not
    by 'QRhiResourceUpdateBatchPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiResourceUpdateBatchPrivate back gives a copy the
    ritual made for Python, in a new cute QRhiResourceUpdateBatchPrivate.
  """

  #  The classes Qt writes inside QRhiResourceUpdateBatchPrivate, each a
  #  class in here as in C++.

  class BufferOp(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiResourceUpdateBatchPrivate::BufferOp: a plain
    Python object standing in front of one C++
    QRhiResourceUpdateBatchPrivate::BufferOp.

    C++ hands a QRhiResourceUpdateBatchPrivate::BufferOp around as a copy, so
    every C++ QRhiResourceUpdateBatchPrivate::BufferOp behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QRhiResourceUpdateBatchPrivate::BufferOp that has
    a ritual and that Python can call so far, 5 names in all:
    'dynamicUpdate', 'changeToDynamicUpdate', 'staticUpload',
    'changeToStaticUpload', 'read'. It can be made from Python, in 2 ways;
    see '__init__'. The data members of Qt's
    QRhiResourceUpdateBatchPrivate::BufferOp that Python can read are
    attributes, 6 in all: 'type', 'buf', 'offset', 'data', 'readSize',
    'result'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QRhiResourceUpdateBatchPrivate::BufferOp::~BufferOp()': the
      destructor: Python removes its C++
      QRhiResourceUpdateBatchPrivate::BufferOp by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QRhiResourceUpdateBatchPrivate::BufferOp is created at the
      first use, not by 'QRhiResourceUpdateBatchPrivate::BufferOp(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRhiResourceUpdateBatchPrivate::BufferOp back gives
      a copy the ritual made for Python, in a new cute
      QRhiResourceUpdateBatchPrivate::BufferOp.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QByteArray = WAIT['QByteArray']
      QRhiBuffer = WAIT['QRhiBuffer']
      QRhiReadbackResult = WAIT['QRhiReadbackResult']

    #  The enums Qt writes inside QRhiResourceUpdateBatchPrivate::BufferOp,
    #  each a class in here as in C++, and the names Qt has for the
    #  combinations of its flags enums.

    class Type(CuteNum):
      """
      The enum 'QRhiResourceUpdateBatchPrivate::BufferOp::Type' of Qt, with
      the 3 names Qt gives in it.
      """

      DynamicUpdate = Kee[int](0)
      StaticUpload = Kee[int](1)
      Read = Kee[int](2)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(QRhiBuffer, int, QByteArray)
    @overload(NoneType, int, QByteArray)
    def dynamicUpdate(
        buf: Optional[QRhiBuffer],
        offset: int,
        data: QByteArray,
    ) -> QRhiResourceUpdateBatchPrivate.BufferOp:
      """
      Calls Qt's 'BufferOp
      QRhiResourceUpdateBatchPrivate::BufferOp::dynamicUpdate(QRhiBuffer
      *buf, quint32 offset, QByteArray data)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhiresourceupdatebatchprivate-bufferop.html

      Parameters
      ----------

      buf : Optional[QRhiBuffer]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      offset : int
        Passed on as it is.

      data : QByteArray
        Passed on as a value: Qt reads the C++ QByteArray, which stays
        Python's own.

      Returns
      -------

      QRhiResourceUpdateBatchPrivate.BufferOp
        A new cute QRhiResourceUpdateBatchPrivate::BufferOp around the copy
        Qt gave back. Python owns it.
      """
      #  BufferOp QRhiResourceUpdateBatchPrivate::BufferOp::dynamicUpdate(
      #      QRhiBuffer *buf, quint32 offset, QByteArray data)
      address = Rituals.callFrom(
          'QtGui',
          'ritual_ZN30QRhiResourceUpdateBatchPrivate8BufferOp13dynamicUpdat'
          'eEP10QRhiBufferj10QByteArray',
          CuteMixin._addressOf(buf), offset, CuteMixin._valueOf(data),
      )
      return QRhiResourceUpdateBatchPrivate.BufferOp._cuteOwning(address)

    @staticmethod
    @overload(QRhiBuffer, int, int, object)
    @overload(NoneType, int, int, object)
    def dynamicUpdate(
        buf: Optional[QRhiBuffer],
        offset: int,
        size: int,
        data: object,
    ) -> QRhiResourceUpdateBatchPrivate.BufferOp:
      """
      Calls Qt's 'BufferOp
      QRhiResourceUpdateBatchPrivate::BufferOp::dynamicUpdate(QRhiBuffer
      *buf, quint32 offset, quint32 size, const void *data)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhiresourceupdatebatchprivate-bufferop.html

      Parameters
      ----------

      buf : Optional[QRhiBuffer]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      offset : int
        Passed on as it is.

      size : int
        Passed on as it is.

      data : object
        Memory Qt reads: any object with the buffer protocol, as bytes, a
        bytearray, a memoryview or an array.array. Qt is handed where it
        begins and reads as much as it needs, as in C++. An int is taken as
        an address and passed on as it is, and None as no address.

      Returns
      -------

      QRhiResourceUpdateBatchPrivate.BufferOp
        A new cute QRhiResourceUpdateBatchPrivate::BufferOp around the copy
        Qt gave back. Python owns it.
      """
      #  BufferOp QRhiResourceUpdateBatchPrivate::BufferOp::dynamicUpdate(
      #      QRhiBuffer *buf, quint32 offset, quint32 size, const void *data)
      data = CuteMixin._memoryOf(data, None, False)
      address = Rituals.callFrom(
          'QtGui',
          'ritual_ZN30QRhiResourceUpdateBatchPrivate8BufferOp13dynamicUpdat'
          'eEP10QRhiBufferjjPKv',
          CuteMixin._addressOf(buf), offset, size, data[0],
      )
      return QRhiResourceUpdateBatchPrivate.BufferOp._cuteOwning(address)

    @staticmethod
    @overload(THIS, QRhiBuffer, int, QByteArray)
    @overload(THIS, NoneType, int, QByteArray)
    @overload(NoneType, QRhiBuffer, int, QByteArray)
    @overload(NoneType, NoneType, int, QByteArray)
    def changeToDynamicUpdate(
        op: Optional[QRhiResourceUpdateBatchPrivate.BufferOp],
        buf: Optional[QRhiBuffer],
        offset: int,
        data: QByteArray,
    ) -> None:
      """
      Calls Qt's 'void
      QRhiResourceUpdateBatchPrivate::BufferOp::changeToDynamicUpdate(
      BufferOp *op, QRhiBuffer *buf, quint32 offset, QByteArray data)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhiresourceupdatebatchprivate-bufferop.html

      Parameters
      ----------

      op : Optional[QRhiResourceUpdateBatchPrivate.BufferOp]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      buf : Optional[QRhiBuffer]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      offset : int
        Passed on as it is.

      data : QByteArray
        Passed on as a value: Qt reads the C++ QByteArray, which stays
        Python's own.
      """
      #  void
      #      QRhiResourceUpdateBatchPrivate::BufferOp::changeToDynamicUpdate(
      #      BufferOp *op, QRhiBuffer *buf, quint32 offset, QByteArray data)
      Rituals.callFrom(
          'QtGui',
          'ritual_ZN30QRhiResourceUpdateBatchPrivate8BufferOp21changeToDyna'
          'micUpdateEPS0_P10QRhiBufferj10QByteArray',
          CuteMixin._addressOf(op), CuteMixin._addressOf(buf), offset,
          CuteMixin._valueOf(data),
      )

    @staticmethod
    @overload(THIS, QRhiBuffer, int, int, object)
    @overload(THIS, NoneType, int, int, object)
    @overload(NoneType, QRhiBuffer, int, int, object)
    @overload(NoneType, NoneType, int, int, object)
    def changeToDynamicUpdate(
        op: Optional[QRhiResourceUpdateBatchPrivate.BufferOp],
        buf: Optional[QRhiBuffer],
        offset: int,
        size: int,
        data: object,
    ) -> None:
      """
      Calls Qt's 'void
      QRhiResourceUpdateBatchPrivate::BufferOp::changeToDynamicUpdate(
      BufferOp *op, QRhiBuffer *buf, quint32 offset, quint32 size, const void
      *data)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhiresourceupdatebatchprivate-bufferop.html

      Parameters
      ----------

      op : Optional[QRhiResourceUpdateBatchPrivate.BufferOp]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      buf : Optional[QRhiBuffer]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      offset : int
        Passed on as it is.

      size : int
        Passed on as it is.

      data : object
        Memory Qt reads: any object with the buffer protocol, as bytes, a
        bytearray, a memoryview or an array.array. Qt is handed where it
        begins and reads as much as it needs, as in C++. An int is taken as
        an address and passed on as it is, and None as no address.
      """
      #  void
      #      QRhiResourceUpdateBatchPrivate::BufferOp::changeToDynamicUpdate(
      #      BufferOp *op, QRhiBuffer *buf, quint32 offset, quint32 size,
      #      const void *data)
      data = CuteMixin._memoryOf(data, None, False)
      Rituals.callFrom(
          'QtGui',
          'ritual_ZN30QRhiResourceUpdateBatchPrivate8BufferOp21changeToDyna'
          'micUpdateEPS0_P10QRhiBufferjjPKv',
          CuteMixin._addressOf(op), CuteMixin._addressOf(buf), offset, size,
          data[0],
      )

    @staticmethod
    @overload(QRhiBuffer, int, QByteArray)
    @overload(NoneType, int, QByteArray)
    def staticUpload(
        buf: Optional[QRhiBuffer],
        offset: int,
        data: QByteArray,
    ) -> QRhiResourceUpdateBatchPrivate.BufferOp:
      """
      Calls Qt's 'BufferOp
      QRhiResourceUpdateBatchPrivate::BufferOp::staticUpload(QRhiBuffer *buf,
      quint32 offset, QByteArray data)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhiresourceupdatebatchprivate-bufferop.html

      Parameters
      ----------

      buf : Optional[QRhiBuffer]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      offset : int
        Passed on as it is.

      data : QByteArray
        Passed on as a value: Qt reads the C++ QByteArray, which stays
        Python's own.

      Returns
      -------

      QRhiResourceUpdateBatchPrivate.BufferOp
        A new cute QRhiResourceUpdateBatchPrivate::BufferOp around the copy
        Qt gave back. Python owns it.
      """
      #  BufferOp QRhiResourceUpdateBatchPrivate::BufferOp::staticUpload(
      #      QRhiBuffer *buf, quint32 offset, QByteArray data)
      address = Rituals.callFrom(
          'QtGui',
          'ritual_ZN30QRhiResourceUpdateBatchPrivate8BufferOp12staticUpload'
          'EP10QRhiBufferj10QByteArray',
          CuteMixin._addressOf(buf), offset, CuteMixin._valueOf(data),
      )
      return QRhiResourceUpdateBatchPrivate.BufferOp._cuteOwning(address)

    @staticmethod
    @overload(QRhiBuffer, int, int, object)
    @overload(NoneType, int, int, object)
    def staticUpload(
        buf: Optional[QRhiBuffer],
        offset: int,
        size: int,
        data: object,
    ) -> QRhiResourceUpdateBatchPrivate.BufferOp:
      """
      Calls Qt's 'BufferOp
      QRhiResourceUpdateBatchPrivate::BufferOp::staticUpload(QRhiBuffer *buf,
      quint32 offset, quint32 size, const void *data)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhiresourceupdatebatchprivate-bufferop.html

      Parameters
      ----------

      buf : Optional[QRhiBuffer]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      offset : int
        Passed on as it is.

      size : int
        Passed on as it is.

      data : object
        Memory Qt reads: any object with the buffer protocol, as bytes, a
        bytearray, a memoryview or an array.array. Qt is handed where it
        begins and reads as much as it needs, as in C++. An int is taken as
        an address and passed on as it is, and None as no address.

      Returns
      -------

      QRhiResourceUpdateBatchPrivate.BufferOp
        A new cute QRhiResourceUpdateBatchPrivate::BufferOp around the copy
        Qt gave back. Python owns it.
      """
      #  BufferOp QRhiResourceUpdateBatchPrivate::BufferOp::staticUpload(
      #      QRhiBuffer *buf, quint32 offset, quint32 size, const void *data)
      data = CuteMixin._memoryOf(data, None, False)
      address = Rituals.callFrom(
          'QtGui',
          'ritual_ZN30QRhiResourceUpdateBatchPrivate8BufferOp12staticUpload'
          'EP10QRhiBufferjjPKv',
          CuteMixin._addressOf(buf), offset, size, data[0],
      )
      return QRhiResourceUpdateBatchPrivate.BufferOp._cuteOwning(address)

    @staticmethod
    @overload(THIS, QRhiBuffer, int, QByteArray)
    @overload(THIS, NoneType, int, QByteArray)
    @overload(NoneType, QRhiBuffer, int, QByteArray)
    @overload(NoneType, NoneType, int, QByteArray)
    def changeToStaticUpload(
        op: Optional[QRhiResourceUpdateBatchPrivate.BufferOp],
        buf: Optional[QRhiBuffer],
        offset: int,
        data: QByteArray,
    ) -> None:
      """
      Calls Qt's 'void
      QRhiResourceUpdateBatchPrivate::BufferOp::changeToStaticUpload(BufferOp
      *op, QRhiBuffer *buf, quint32 offset, QByteArray data)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhiresourceupdatebatchprivate-bufferop.html

      Parameters
      ----------

      op : Optional[QRhiResourceUpdateBatchPrivate.BufferOp]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      buf : Optional[QRhiBuffer]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      offset : int
        Passed on as it is.

      data : QByteArray
        Passed on as a value: Qt reads the C++ QByteArray, which stays
        Python's own.
      """
      #  void QRhiResourceUpdateBatchPrivate::BufferOp::changeToStaticUpload(
      #      BufferOp *op, QRhiBuffer *buf, quint32 offset, QByteArray data)
      Rituals.callFrom(
          'QtGui',
          'ritual_ZN30QRhiResourceUpdateBatchPrivate8BufferOp20changeToStat'
          'icUploadEPS0_P10QRhiBufferj10QByteArray',
          CuteMixin._addressOf(op), CuteMixin._addressOf(buf), offset,
          CuteMixin._valueOf(data),
      )

    @staticmethod
    @overload(THIS, QRhiBuffer, int, int, object)
    @overload(THIS, NoneType, int, int, object)
    @overload(NoneType, QRhiBuffer, int, int, object)
    @overload(NoneType, NoneType, int, int, object)
    def changeToStaticUpload(
        op: Optional[QRhiResourceUpdateBatchPrivate.BufferOp],
        buf: Optional[QRhiBuffer],
        offset: int,
        size: int,
        data: object,
    ) -> None:
      """
      Calls Qt's 'void
      QRhiResourceUpdateBatchPrivate::BufferOp::changeToStaticUpload(BufferOp
      *op, QRhiBuffer *buf, quint32 offset, quint32 size, const void *data)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhiresourceupdatebatchprivate-bufferop.html

      Parameters
      ----------

      op : Optional[QRhiResourceUpdateBatchPrivate.BufferOp]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      buf : Optional[QRhiBuffer]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      offset : int
        Passed on as it is.

      size : int
        Passed on as it is.

      data : object
        Memory Qt reads: any object with the buffer protocol, as bytes, a
        bytearray, a memoryview or an array.array. Qt is handed where it
        begins and reads as much as it needs, as in C++. An int is taken as
        an address and passed on as it is, and None as no address.
      """
      #  void QRhiResourceUpdateBatchPrivate::BufferOp::changeToStaticUpload(
      #      BufferOp *op, QRhiBuffer *buf, quint32 offset, quint32 size,
      #      const void *data)
      data = CuteMixin._memoryOf(data, None, False)
      Rituals.callFrom(
          'QtGui',
          'ritual_ZN30QRhiResourceUpdateBatchPrivate8BufferOp20changeToStat'
          'icUploadEPS0_P10QRhiBufferjjPKv',
          CuteMixin._addressOf(op), CuteMixin._addressOf(buf), offset, size,
          data[0],
      )

    @staticmethod
    @overload(QRhiBuffer, int, int, QRhiReadbackResult)
    @overload(QRhiBuffer, int, int, NoneType)
    @overload(NoneType, int, int, QRhiReadbackResult)
    @overload(NoneType, int, int, NoneType)
    def read(
        buf: Optional[QRhiBuffer],
        offset: int,
        size: int,
        result: Optional[QRhiReadbackResult],
    ) -> QRhiResourceUpdateBatchPrivate.BufferOp:
      """
      Calls Qt's 'BufferOp
      QRhiResourceUpdateBatchPrivate::BufferOp::read(QRhiBuffer *buf, quint32
      offset, quint32 size, QRhiReadbackResult *result)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhiresourceupdatebatchprivate-bufferop.html

      Parameters
      ----------

      buf : Optional[QRhiBuffer]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      offset : int
        Passed on as it is.

      size : int
        Passed on as it is.

      result : Optional[QRhiReadbackResult]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      Returns
      -------

      QRhiResourceUpdateBatchPrivate.BufferOp
        A new cute QRhiResourceUpdateBatchPrivate::BufferOp around the copy
        Qt gave back. Python owns it.
      """
      #  BufferOp QRhiResourceUpdateBatchPrivate::BufferOp::read(QRhiBuffer
      #      *buf, quint32 offset, quint32 size, QRhiReadbackResult *result)
      address = Rituals.callFrom(
          'QtGui',
          'ritual_ZN30QRhiResourceUpdateBatchPrivate8BufferOp4readEP10QRhiB'
          'ufferjjP18QRhiReadbackResult',
          CuteMixin._addressOf(buf), offset, size,
          CuteMixin._addressOf(result),
      )
      return QRhiResourceUpdateBatchPrivate.BufferOp._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRhiResourceUpdateBatchPrivate::BufferOp'

    #  Qt's '~QRhiResourceUpdateBatchPrivate::BufferOp()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QRhiResourceUpdateBatchPrivate::BufferOp behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN30QRhiResourceUpdateBatchPrivate8BufferOpD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRhiResourceUpdateBatchPrivate::BufferOp,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    type = Field()
    buf = Field()
    offset = Field()
    data = Field()
    readSize = Field()
    result = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.GET
    def _getType(self) -> Type:
      """
      Reads Qt's data member 'QRhiResourceUpdateBatchPrivate::BufferOp::Type
      QRhiResourceUpdateBatchPrivate::BufferOp::type'.
      """
      #  reads the data member Type
      #      QRhiResourceUpdateBatchPrivate::BufferOp::type
      return QRhiResourceUpdateBatchPrivate.BufferOp.Type(self.uglySide.call(
          'ritual_get_30QRhiResourceUpdateBatchPrivate8BufferOp4type',
      ))

    @buf.GET
    def _getBuf(self) -> Optional[QRhiBuffer]:
      """
      Reads Qt's data member 'QRhiBuffer *
      QRhiResourceUpdateBatchPrivate::BufferOp::buf'.
      """
      #  reads the data member QRhiBuffer *
      #      QRhiResourceUpdateBatchPrivate::BufferOp::buf
      address = self.uglySide.call(
          'ritual_get_30QRhiResourceUpdateBatchPrivate8BufferOp3buf',
      )
      from . import QRhiBuffer
      return QRhiBuffer._cuteAt(address)

    @offset.GET
    def _getOffset(self) -> int:
      """
      Reads Qt's data member 'quint32
      QRhiResourceUpdateBatchPrivate::BufferOp::offset'.
      """
      #  reads the data member quint32
      #      QRhiResourceUpdateBatchPrivate::BufferOp::offset
      return self.uglySide.call(
          'ritual_get_30QRhiResourceUpdateBatchPrivate8BufferOp6offset',
      )

    @data.GET
    def _getData(self) -> QRhiBufferData:
      """
      Reads Qt's data member 'QRhiBufferData
      QRhiResourceUpdateBatchPrivate::BufferOp::data' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QRhiResourceUpdateBatchPrivate::BufferOp. It keeps this object alive
      while it is held.
      """
      #  reads the data member QRhiBufferData
      #      QRhiResourceUpdateBatchPrivate::BufferOp::data
      address = self.uglySide.call(
          'ritual_get_30QRhiResourceUpdateBatchPrivate8BufferOp4data',
      )
      from . import QRhiBufferData
      return QRhiBufferData._cuteInside(address, self)

    @readSize.GET
    def _getReadSize(self) -> int:
      """
      Reads Qt's data member 'quint32
      QRhiResourceUpdateBatchPrivate::BufferOp::readSize'.
      """
      #  reads the data member quint32
      #      QRhiResourceUpdateBatchPrivate::BufferOp::readSize
      return self.uglySide.call(
          'ritual_get_30QRhiResourceUpdateBatchPrivate8BufferOp8readSize',
      )

    @result.GET
    def _getResult(self) -> Optional[QRhiReadbackResult]:
      """
      Reads Qt's data member 'QRhiReadbackResult *
      QRhiResourceUpdateBatchPrivate::BufferOp::result'.
      """
      #  reads the data member QRhiReadbackResult *
      #      QRhiResourceUpdateBatchPrivate::BufferOp::result
      address = self.uglySide.call(
          'ritual_get_30QRhiResourceUpdateBatchPrivate8BufferOp6result',
      )
      from . import QRhiReadbackResult
      return QRhiReadbackResult._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.SET
    def _setType(self, value: Type) -> None:
      """
      Writes Qt's data member 'QRhiResourceUpdateBatchPrivate::BufferOp::Type
      QRhiResourceUpdateBatchPrivate::BufferOp::type'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QRhiResourceUpdateBatchPrivate.BufferOp.Type):
        raise TypeException(
            'type', value, QRhiResourceUpdateBatchPrivate.BufferOp.Type)
      #  writes the data member Type
      #      QRhiResourceUpdateBatchPrivate::BufferOp::type
      self.uglySide.call(
          'ritual_set_30QRhiResourceUpdateBatchPrivate8BufferOp4type',
          value.value,
      )

    @buf.SET
    def _setBuf(self, value: QRhiBuffer) -> None:
      """
      Writes Qt's data member 'QRhiBuffer *
      QRhiResourceUpdateBatchPrivate::BufferOp::buf'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QRhiBuffer
      if not isinstance(value, (QRhiBuffer, NoneType)):
        raise TypeException('buf', value, QRhiBuffer, NoneType)
      #  writes the data member QRhiBuffer *
      #      QRhiResourceUpdateBatchPrivate::BufferOp::buf
      self.uglySide.call(
          'ritual_set_30QRhiResourceUpdateBatchPrivate8BufferOp3buf',
          self._addressOf(value),
      )

    @offset.SET
    def _setOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QRhiResourceUpdateBatchPrivate::BufferOp::offset'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('offset', value, int)
      #  writes the data member quint32
      #      QRhiResourceUpdateBatchPrivate::BufferOp::offset
      self.uglySide.call(
          'ritual_set_30QRhiResourceUpdateBatchPrivate8BufferOp6offset',
          value,
      )

    @data.SET
    def _setData(self, value: QRhiBufferData) -> None:
      """
      Writes Qt's data member 'QRhiBufferData
      QRhiResourceUpdateBatchPrivate::BufferOp::data'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QRhiBufferData
      if not isinstance(value, QRhiBufferData):
        raise TypeException('data', value, QRhiBufferData)
      #  writes the data member QRhiBufferData
      #      QRhiResourceUpdateBatchPrivate::BufferOp::data
      self.uglySide.call(
          'ritual_set_30QRhiResourceUpdateBatchPrivate8BufferOp4data',
          self._valueOf(value),
      )

    @readSize.SET
    def _setReadSize(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QRhiResourceUpdateBatchPrivate::BufferOp::readSize'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('readSize', value, int)
      #  writes the data member quint32
      #      QRhiResourceUpdateBatchPrivate::BufferOp::readSize
      self.uglySide.call(
          'ritual_set_30QRhiResourceUpdateBatchPrivate8BufferOp8readSize',
          value,
      )

    @result.SET
    def _setResult(self, value: QRhiReadbackResult) -> None:
      """
      Writes Qt's data member 'QRhiReadbackResult *
      QRhiResourceUpdateBatchPrivate::BufferOp::result'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QRhiReadbackResult
      if not isinstance(value, (QRhiReadbackResult, NoneType)):
        raise TypeException('result', value, QRhiReadbackResult, NoneType)
      #  writes the data member QRhiReadbackResult *
      #      QRhiResourceUpdateBatchPrivate::BufferOp::result
      self.uglySide.call(
          'ritual_set_30QRhiResourceUpdateBatchPrivate8BufferOp6result',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> BufferOp:
      """
      Gives a new QRhiResourceUpdateBatchPrivate::BufferOp made by Qt's copy
      constructor: a C++ QRhiResourceUpdateBatchPrivate::BufferOp of its own,
      which Python owns, holding what this one holds.
      """
      return QRhiResourceUpdateBatchPrivate.BufferOp(self)

    def __deepcopy__(self, memo: dict) -> BufferOp:
      """As '__copy__': C++ copies a QRhiResourceUpdateBatchPrivate::BufferOp whole."""
      return QRhiResourceUpdateBatchPrivate.BufferOp(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRhiResourceUpdateBatchPrivate::BufferOp::BufferOp()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhiresourceupdatebatchprivate-bufferop.html
      """
      #  QRhiResourceUpdateBatchPrivate::BufferOp::BufferOp()
      self._noteCreation(
          QRhiResourceUpdateBatchPrivate.BufferOp, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN30QRhiResourceUpdateBatchPrivate8BufferOpC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QRhiResourceUpdateBatchPrivate.BufferOp,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QRhiResourceUpdateBatchPrivate::BufferOp::BufferOp(const
      QRhiResourceUpdateBatchPrivate::BufferOp &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhiresourceupdatebatchprivate-bufferop.html

      Parameters
      ----------

      other : QRhiResourceUpdateBatchPrivate.BufferOp
        Passed on as a value: Qt reads the C++
        QRhiResourceUpdateBatchPrivate::BufferOp, which stays Python's own.
      """
      #  QRhiResourceUpdateBatchPrivate::BufferOp::BufferOp(const
      #      QRhiResourceUpdateBatchPrivate::BufferOp &other)
      self._noteCreation(
          QRhiResourceUpdateBatchPrivate.BufferOp, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN30QRhiResourceUpdateBatchPrivate8BufferOpC1ERKS0_',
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

  class TextureOp(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiResourceUpdateBatchPrivate::TextureOp: a plain
    Python object standing in front of one C++
    QRhiResourceUpdateBatchPrivate::TextureOp.

    C++ hands a QRhiResourceUpdateBatchPrivate::TextureOp around as a copy,
    so every C++ QRhiResourceUpdateBatchPrivate::TextureOp behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QRhiResourceUpdateBatchPrivate::TextureOp that has
    a ritual and that Python can call so far, 4 names in all: 'upload',
    'copy', 'read', 'genMips'. It can be made from Python, in 2 ways; see
    '__init__'. The data members of Qt's
    QRhiResourceUpdateBatchPrivate::TextureOp that Python can read are
    attributes, 6 in all: 'type', 'dst', 'src', 'desc', 'rb', 'result'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QRhiResourceUpdateBatchPrivate::TextureOp::~TextureOp()': the
      destructor: Python removes its C++
      QRhiResourceUpdateBatchPrivate::TextureOp by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QRhiResourceUpdateBatchPrivate::TextureOp is created at the
      first use, not by 'QRhiResourceUpdateBatchPrivate::TextureOp(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRhiResourceUpdateBatchPrivate::TextureOp back
      gives a copy the ritual made for Python, in a new cute
      QRhiResourceUpdateBatchPrivate::TextureOp.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QRhiReadbackDescription = WAIT['QRhiReadbackDescription']
      QRhiReadbackResult = WAIT['QRhiReadbackResult']
      QRhiTexture = WAIT['QRhiTexture']
      QRhiTextureCopyDescription = WAIT['QRhiTextureCopyDescription']
      QRhiTextureUploadDescription = WAIT['QRhiTextureUploadDescription']

    #  The enums Qt writes inside QRhiResourceUpdateBatchPrivate::TextureOp,
    #  each a class in here as in C++, and the names Qt has for the
    #  combinations of its flags enums.

    class Type(CuteNum):
      """
      The enum 'QRhiResourceUpdateBatchPrivate::TextureOp::Type' of Qt, with
      the 4 names Qt gives in it.
      """

      Upload = Kee[int](0)
      Copy = Kee[int](1)
      Read = Kee[int](2)
      GenMips = Kee[int](3)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(QRhiTexture, QRhiTextureUploadDescription)
    @overload(NoneType, QRhiTextureUploadDescription)
    def upload(
        tex: Optional[QRhiTexture],
        desc: QRhiTextureUploadDescription,
    ) -> QRhiResourceUpdateBatchPrivate.TextureOp:
      """
      Calls Qt's 'TextureOp
      QRhiResourceUpdateBatchPrivate::TextureOp::upload(QRhiTexture *tex,
      const QRhiTextureUploadDescription &desc)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhiresourceupdatebatchprivate-textureop.html

      Parameters
      ----------

      tex : Optional[QRhiTexture]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      desc : QRhiTextureUploadDescription
        Passed on as a value: Qt reads the C++ QRhiTextureUploadDescription,
        which stays Python's own.

      Returns
      -------

      QRhiResourceUpdateBatchPrivate.TextureOp
        A new cute QRhiResourceUpdateBatchPrivate::TextureOp around the copy
        Qt gave back. Python owns it.
      """
      #  TextureOp
      #      QRhiResourceUpdateBatchPrivate::TextureOp::upload(QRhiTexture
      #      *tex, const QRhiTextureUploadDescription &desc)
      address = Rituals.callFrom(
          'QtGui',
          'ritual_ZN30QRhiResourceUpdateBatchPrivate9TextureOp6uploadEP11QR'
          'hiTextureRK28QRhiTextureUploadDescription',
          CuteMixin._addressOf(tex), CuteMixin._valueOf(desc),
      )
      return QRhiResourceUpdateBatchPrivate.TextureOp._cuteOwning(address)

    @staticmethod
    @overload(QRhiTexture, QRhiTexture, QRhiTextureCopyDescription)
    @overload(QRhiTexture, NoneType, QRhiTextureCopyDescription)
    @overload(NoneType, QRhiTexture, QRhiTextureCopyDescription)
    @overload(NoneType, NoneType, QRhiTextureCopyDescription)
    def copy(
        dst: Optional[QRhiTexture],
        src: Optional[QRhiTexture],
        desc: QRhiTextureCopyDescription,
    ) -> QRhiResourceUpdateBatchPrivate.TextureOp:
      """
      Calls Qt's 'TextureOp
      QRhiResourceUpdateBatchPrivate::TextureOp::copy(QRhiTexture *dst,
      QRhiTexture *src, const QRhiTextureCopyDescription &desc)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhiresourceupdatebatchprivate-textureop.html

      Parameters
      ----------

      dst : Optional[QRhiTexture]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      src : Optional[QRhiTexture]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      desc : QRhiTextureCopyDescription
        Passed on as a value: Qt reads the C++ QRhiTextureCopyDescription,
        which stays Python's own.

      Returns
      -------

      QRhiResourceUpdateBatchPrivate.TextureOp
        A new cute QRhiResourceUpdateBatchPrivate::TextureOp around the copy
        Qt gave back. Python owns it.
      """
      #  TextureOp
      #      QRhiResourceUpdateBatchPrivate::TextureOp::copy(QRhiTexture
      #      *dst, QRhiTexture *src, const QRhiTextureCopyDescription &desc)
      address = Rituals.callFrom(
          'QtGui',
          'ritual_ZN30QRhiResourceUpdateBatchPrivate9TextureOp4copyEP11QRhi'
          'TextureS2_RK26QRhiTextureCopyDescription',
          CuteMixin._addressOf(dst), CuteMixin._addressOf(src),
          CuteMixin._valueOf(desc),
      )
      return QRhiResourceUpdateBatchPrivate.TextureOp._cuteOwning(address)

    @staticmethod
    @overload(QRhiReadbackDescription, QRhiReadbackResult)
    @overload(QRhiReadbackDescription, NoneType)
    def read(
        rb: QRhiReadbackDescription,
        result: Optional[QRhiReadbackResult],
    ) -> QRhiResourceUpdateBatchPrivate.TextureOp:
      """
      Calls Qt's 'TextureOp
      QRhiResourceUpdateBatchPrivate::TextureOp::read(const
      QRhiReadbackDescription &rb, QRhiReadbackResult *result)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhiresourceupdatebatchprivate-textureop.html

      Parameters
      ----------

      rb : QRhiReadbackDescription
        Passed on as a value: Qt reads the C++ QRhiReadbackDescription, which
        stays Python's own.

      result : Optional[QRhiReadbackResult]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      Returns
      -------

      QRhiResourceUpdateBatchPrivate.TextureOp
        A new cute QRhiResourceUpdateBatchPrivate::TextureOp around the copy
        Qt gave back. Python owns it.
      """
      #  TextureOp QRhiResourceUpdateBatchPrivate::TextureOp::read(const
      #      QRhiReadbackDescription &rb, QRhiReadbackResult *result)
      address = Rituals.callFrom(
          'QtGui',
          'ritual_ZN30QRhiResourceUpdateBatchPrivate9TextureOp4readERK23QRh'
          'iReadbackDescriptionP18QRhiReadbackResult',
          CuteMixin._valueOf(rb), CuteMixin._addressOf(result),
      )
      return QRhiResourceUpdateBatchPrivate.TextureOp._cuteOwning(address)

    @staticmethod
    @overload(QRhiTexture)
    @overload(NoneType)
    def genMips(
        tex: Optional[QRhiTexture],
    ) -> QRhiResourceUpdateBatchPrivate.TextureOp:
      """
      Calls Qt's 'TextureOp
      QRhiResourceUpdateBatchPrivate::TextureOp::genMips(QRhiTexture *tex)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhiresourceupdatebatchprivate-textureop.html

      Parameters
      ----------

      tex : Optional[QRhiTexture]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      Returns
      -------

      QRhiResourceUpdateBatchPrivate.TextureOp
        A new cute QRhiResourceUpdateBatchPrivate::TextureOp around the copy
        Qt gave back. Python owns it.
      """
      #  TextureOp
      #      QRhiResourceUpdateBatchPrivate::TextureOp::genMips(QRhiTexture
      #      *tex)
      address = Rituals.callFrom(
          'QtGui',
          'ritual_ZN30QRhiResourceUpdateBatchPrivate9TextureOp7genMipsEP11Q'
          'RhiTexture',
          CuteMixin._addressOf(tex),
      )
      return QRhiResourceUpdateBatchPrivate.TextureOp._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRhiResourceUpdateBatchPrivate::TextureOp'

    #  Qt's '~QRhiResourceUpdateBatchPrivate::TextureOp()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QRhiResourceUpdateBatchPrivate::TextureOp behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN30QRhiResourceUpdateBatchPrivate9TextureOpD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRhiResourceUpdateBatchPrivate::TextureOp,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    type = Field()
    dst = Field()
    src = Field()
    desc = Field()
    rb = Field()
    result = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.GET
    def _getType(self) -> Type:
      """
      Reads Qt's data member 'QRhiResourceUpdateBatchPrivate::TextureOp::Type
      QRhiResourceUpdateBatchPrivate::TextureOp::type'.
      """
      #  reads the data member Type
      #      QRhiResourceUpdateBatchPrivate::TextureOp::type
      return QRhiResourceUpdateBatchPrivate.TextureOp.Type(
          self.uglySide.call(
              'ritual_get_30QRhiResourceUpdateBatchPrivate9TextureOp4type',
          ))

    @dst.GET
    def _getDst(self) -> Optional[QRhiTexture]:
      """
      Reads Qt's data member 'QRhiTexture *
      QRhiResourceUpdateBatchPrivate::TextureOp::dst'.
      """
      #  reads the data member QRhiTexture *
      #      QRhiResourceUpdateBatchPrivate::TextureOp::dst
      address = self.uglySide.call(
          'ritual_get_30QRhiResourceUpdateBatchPrivate9TextureOp3dst',
      )
      from . import QRhiTexture
      return QRhiTexture._cuteAt(address)

    @src.GET
    def _getSrc(self) -> Optional[QRhiTexture]:
      """
      Reads Qt's data member 'QRhiTexture *
      QRhiResourceUpdateBatchPrivate::TextureOp::src'.
      """
      #  reads the data member QRhiTexture *
      #      QRhiResourceUpdateBatchPrivate::TextureOp::src
      address = self.uglySide.call(
          'ritual_get_30QRhiResourceUpdateBatchPrivate9TextureOp3src',
      )
      from . import QRhiTexture
      return QRhiTexture._cuteAt(address)

    @desc.GET
    def _getDesc(self) -> QRhiTextureCopyDescription:
      """
      Reads Qt's data member 'QRhiTextureCopyDescription
      QRhiResourceUpdateBatchPrivate::TextureOp::desc' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QRhiResourceUpdateBatchPrivate::TextureOp. It keeps this
      object alive while it is held.
      """
      #  reads the data member QRhiTextureCopyDescription
      #      QRhiResourceUpdateBatchPrivate::TextureOp::desc
      address = self.uglySide.call(
          'ritual_get_30QRhiResourceUpdateBatchPrivate9TextureOp4desc',
      )
      from . import QRhiTextureCopyDescription
      return QRhiTextureCopyDescription._cuteInside(address, self)

    @rb.GET
    def _getRb(self) -> QRhiReadbackDescription:
      """
      Reads Qt's data member 'QRhiReadbackDescription
      QRhiResourceUpdateBatchPrivate::TextureOp::rb' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QRhiResourceUpdateBatchPrivate::TextureOp. It keeps this object alive
      while it is held.
      """
      #  reads the data member QRhiReadbackDescription
      #      QRhiResourceUpdateBatchPrivate::TextureOp::rb
      address = self.uglySide.call(
          'ritual_get_30QRhiResourceUpdateBatchPrivate9TextureOp2rb',
      )
      from . import QRhiReadbackDescription
      return QRhiReadbackDescription._cuteInside(address, self)

    @result.GET
    def _getResult(self) -> Optional[QRhiReadbackResult]:
      """
      Reads Qt's data member 'QRhiReadbackResult *
      QRhiResourceUpdateBatchPrivate::TextureOp::result'.
      """
      #  reads the data member QRhiReadbackResult *
      #      QRhiResourceUpdateBatchPrivate::TextureOp::result
      address = self.uglySide.call(
          'ritual_get_30QRhiResourceUpdateBatchPrivate9TextureOp6result',
      )
      from . import QRhiReadbackResult
      return QRhiReadbackResult._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.SET
    def _setType(self, value: Type) -> None:
      """
      Writes Qt's data member
      'QRhiResourceUpdateBatchPrivate::TextureOp::Type
      QRhiResourceUpdateBatchPrivate::TextureOp::type'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QRhiResourceUpdateBatchPrivate.TextureOp.Type):
        raise TypeException(
            'type', value, QRhiResourceUpdateBatchPrivate.TextureOp.Type)
      #  writes the data member Type
      #      QRhiResourceUpdateBatchPrivate::TextureOp::type
      self.uglySide.call(
          'ritual_set_30QRhiResourceUpdateBatchPrivate9TextureOp4type',
          value.value,
      )

    @dst.SET
    def _setDst(self, value: QRhiTexture) -> None:
      """
      Writes Qt's data member 'QRhiTexture *
      QRhiResourceUpdateBatchPrivate::TextureOp::dst'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QRhiTexture
      if not isinstance(value, (QRhiTexture, NoneType)):
        raise TypeException('dst', value, QRhiTexture, NoneType)
      #  writes the data member QRhiTexture *
      #      QRhiResourceUpdateBatchPrivate::TextureOp::dst
      self.uglySide.call(
          'ritual_set_30QRhiResourceUpdateBatchPrivate9TextureOp3dst',
          self._addressOf(value),
      )

    @src.SET
    def _setSrc(self, value: QRhiTexture) -> None:
      """
      Writes Qt's data member 'QRhiTexture *
      QRhiResourceUpdateBatchPrivate::TextureOp::src'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QRhiTexture
      if not isinstance(value, (QRhiTexture, NoneType)):
        raise TypeException('src', value, QRhiTexture, NoneType)
      #  writes the data member QRhiTexture *
      #      QRhiResourceUpdateBatchPrivate::TextureOp::src
      self.uglySide.call(
          'ritual_set_30QRhiResourceUpdateBatchPrivate9TextureOp3src',
          self._addressOf(value),
      )

    @desc.SET
    def _setDesc(self, value: QRhiTextureCopyDescription) -> None:
      """
      Writes Qt's data member 'QRhiTextureCopyDescription
      QRhiResourceUpdateBatchPrivate::TextureOp::desc'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QRhiTextureCopyDescription
      if not isinstance(value, QRhiTextureCopyDescription):
        raise TypeException('desc', value, QRhiTextureCopyDescription)
      #  writes the data member QRhiTextureCopyDescription
      #      QRhiResourceUpdateBatchPrivate::TextureOp::desc
      self.uglySide.call(
          'ritual_set_30QRhiResourceUpdateBatchPrivate9TextureOp4desc',
          self._valueOf(value),
      )

    @rb.SET
    def _setRb(self, value: QRhiReadbackDescription) -> None:
      """
      Writes Qt's data member 'QRhiReadbackDescription
      QRhiResourceUpdateBatchPrivate::TextureOp::rb'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QRhiReadbackDescription
      if not isinstance(value, QRhiReadbackDescription):
        raise TypeException('rb', value, QRhiReadbackDescription)
      #  writes the data member QRhiReadbackDescription
      #      QRhiResourceUpdateBatchPrivate::TextureOp::rb
      self.uglySide.call(
          'ritual_set_30QRhiResourceUpdateBatchPrivate9TextureOp2rb',
          self._valueOf(value),
      )

    @result.SET
    def _setResult(self, value: QRhiReadbackResult) -> None:
      """
      Writes Qt's data member 'QRhiReadbackResult *
      QRhiResourceUpdateBatchPrivate::TextureOp::result'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QRhiReadbackResult
      if not isinstance(value, (QRhiReadbackResult, NoneType)):
        raise TypeException('result', value, QRhiReadbackResult, NoneType)
      #  writes the data member QRhiReadbackResult *
      #      QRhiResourceUpdateBatchPrivate::TextureOp::result
      self.uglySide.call(
          'ritual_set_30QRhiResourceUpdateBatchPrivate9TextureOp6result',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TextureOp:
      """
      Gives a new QRhiResourceUpdateBatchPrivate::TextureOp made by Qt's copy
      constructor: a C++ QRhiResourceUpdateBatchPrivate::TextureOp of its
      own, which Python owns, holding what this one holds.
      """
      return QRhiResourceUpdateBatchPrivate.TextureOp(self)

    def __deepcopy__(self, memo: dict) -> TextureOp:
      """As '__copy__': C++ copies a QRhiResourceUpdateBatchPrivate::TextureOp whole."""
      return QRhiResourceUpdateBatchPrivate.TextureOp(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRhiResourceUpdateBatchPrivate::TextureOp::TextureOp()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhiresourceupdatebatchprivate-textureop.html
      """
      #  QRhiResourceUpdateBatchPrivate::TextureOp::TextureOp()
      self._noteCreation(
          QRhiResourceUpdateBatchPrivate.TextureOp, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN30QRhiResourceUpdateBatchPrivate9TextureOpC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QRhiResourceUpdateBatchPrivate.TextureOp,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QRhiResourceUpdateBatchPrivate::TextureOp::TextureOp(const
      QRhiResourceUpdateBatchPrivate::TextureOp &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhiresourceupdatebatchprivate-textureop.html

      Parameters
      ----------

      other : QRhiResourceUpdateBatchPrivate.TextureOp
        Passed on as a value: Qt reads the C++
        QRhiResourceUpdateBatchPrivate::TextureOp, which stays Python's own.
      """
      #  QRhiResourceUpdateBatchPrivate::TextureOp::TextureOp(const
      #      QRhiResourceUpdateBatchPrivate::TextureOp &other)
      self._noteCreation(
          QRhiResourceUpdateBatchPrivate.TextureOp, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN30QRhiResourceUpdateBatchPrivate9TextureOpC1ERKS0_',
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
  @overload(QRhiResourceUpdateBatch)
  @overload(NoneType)
  def get(
      b: Optional[QRhiResourceUpdateBatch],
  ) -> Optional[QRhiResourceUpdateBatchPrivate]:
    """
    Calls Qt's 'QRhiResourceUpdateBatchPrivate
    *QRhiResourceUpdateBatchPrivate::get(QRhiResourceUpdateBatch *b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiresourceupdatebatchprivate.html#get

    Parameters
    ----------

    b : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QRhiResourceUpdateBatchPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiResourceUpdateBatchPrivate
    #      *QRhiResourceUpdateBatchPrivate::get(QRhiResourceUpdateBatch *b)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN30QRhiResourceUpdateBatchPrivate3getEP23QRhiResourceUpdat'
        'eBatch',
        CuteMixin._addressOf(b),
    )
    return QRhiResourceUpdateBatchPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiResourceUpdateBatchPrivate'

  #  Qt's '~QRhiResourceUpdateBatchPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QRhiResourceUpdateBatchPrivate behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN30QRhiResourceUpdateBatchPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiResourceUpdateBatchPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  activeBufferOpCount = Field()
  activeTextureOpCount = Field()
  q = Field()
  rhi = Field()
  poolIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @activeBufferOpCount.GET
  def _getActiveBufferOpCount(self) -> int:
    """
    Reads Qt's data member 'int
    QRhiResourceUpdateBatchPrivate::activeBufferOpCount'.
    """
    #  reads the data member int
    #      QRhiResourceUpdateBatchPrivate::activeBufferOpCount
    return self.uglySide.call(
        'ritual_get_30QRhiResourceUpdateBatchPrivate19activeBufferOpCount',
    )

  @activeTextureOpCount.GET
  def _getActiveTextureOpCount(self) -> int:
    """
    Reads Qt's data member 'int
    QRhiResourceUpdateBatchPrivate::activeTextureOpCount'.
    """
    #  reads the data member int
    #      QRhiResourceUpdateBatchPrivate::activeTextureOpCount
    return self.uglySide.call(
        'ritual_get_30QRhiResourceUpdateBatchPrivate20activeTextureOpCount',
    )

  @q.GET
  def _getQ(self) -> Optional[QRhiResourceUpdateBatch]:
    """
    Reads Qt's data member 'QRhiResourceUpdateBatch *
    QRhiResourceUpdateBatchPrivate::q'.
    """
    #  reads the data member QRhiResourceUpdateBatch *
    #      QRhiResourceUpdateBatchPrivate::q
    address = self.uglySide.call(
        'ritual_get_30QRhiResourceUpdateBatchPrivate1q',
    )
    from . import QRhiResourceUpdateBatch
    return QRhiResourceUpdateBatch._cuteAt(address)

  @rhi.GET
  def _getRhi(self) -> Optional[QRhiImplementation]:
    """
    Reads Qt's data member 'QRhiImplementation *
    QRhiResourceUpdateBatchPrivate::rhi'.
    """
    #  reads the data member QRhiImplementation *
    #      QRhiResourceUpdateBatchPrivate::rhi
    address = self.uglySide.call(
        'ritual_get_30QRhiResourceUpdateBatchPrivate3rhi',
    )
    from . import QRhiImplementation
    return QRhiImplementation._cuteAt(address)

  @poolIndex.GET
  def _getPoolIndex(self) -> int:
    """
    Reads Qt's data member 'int QRhiResourceUpdateBatchPrivate::poolIndex'.
    """
    #  reads the data member int QRhiResourceUpdateBatchPrivate::poolIndex
    return self.uglySide.call(
        'ritual_get_30QRhiResourceUpdateBatchPrivate9poolIndex',
    )

  def hasOptimalCapacity(self) -> bool:
    """
    Calls Qt's 'bool QRhiResourceUpdateBatchPrivate::hasOptimalCapacity()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiresourceupdatebatchprivate.html
    """
    #  bool QRhiResourceUpdateBatchPrivate::hasOptimalCapacity() const
    return self.uglySide.call(
        'ritual_ZNK30QRhiResourceUpdateBatchPrivate18hasOptimalCapacityEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @activeBufferOpCount.SET
  def _setActiveBufferOpCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QRhiResourceUpdateBatchPrivate::activeBufferOpCount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('activeBufferOpCount', value, int)
    #  writes the data member int
    #      QRhiResourceUpdateBatchPrivate::activeBufferOpCount
    self.uglySide.call(
        'ritual_set_30QRhiResourceUpdateBatchPrivate19activeBufferOpCount',
        value,
    )

  @activeTextureOpCount.SET
  def _setActiveTextureOpCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QRhiResourceUpdateBatchPrivate::activeTextureOpCount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('activeTextureOpCount', value, int)
    #  writes the data member int
    #      QRhiResourceUpdateBatchPrivate::activeTextureOpCount
    self.uglySide.call(
        'ritual_set_30QRhiResourceUpdateBatchPrivate20activeTextureOpCount',
        value,
    )

  @q.SET
  def _setQ(self, value: QRhiResourceUpdateBatch) -> None:
    """
    Writes Qt's data member 'QRhiResourceUpdateBatch *
    QRhiResourceUpdateBatchPrivate::q'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QRhiResourceUpdateBatch
    if not isinstance(value, (QRhiResourceUpdateBatch, NoneType)):
      raise TypeException('q', value, QRhiResourceUpdateBatch, NoneType)
    #  writes the data member QRhiResourceUpdateBatch *
    #      QRhiResourceUpdateBatchPrivate::q
    self.uglySide.call(
        'ritual_set_30QRhiResourceUpdateBatchPrivate1q',
        self._addressOf(value),
    )

  @rhi.SET
  def _setRhi(self, value: QRhiImplementation) -> None:
    """
    Writes Qt's data member 'QRhiImplementation *
    QRhiResourceUpdateBatchPrivate::rhi'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QRhiImplementation
    if not isinstance(value, (QRhiImplementation, NoneType)):
      raise TypeException('rhi', value, QRhiImplementation, NoneType)
    #  writes the data member QRhiImplementation *
    #      QRhiResourceUpdateBatchPrivate::rhi
    self.uglySide.call(
        'ritual_set_30QRhiResourceUpdateBatchPrivate3rhi',
        self._addressOf(value),
    )

  @poolIndex.SET
  def _setPoolIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRhiResourceUpdateBatchPrivate::poolIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('poolIndex', value, int)
    #  writes the data member int QRhiResourceUpdateBatchPrivate::poolIndex
    self.uglySide.call(
        'ritual_set_30QRhiResourceUpdateBatchPrivate9poolIndex', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiResourceUpdateBatchPrivate:
    """
    Gives a new QRhiResourceUpdateBatchPrivate made by Qt's copy constructor:
    a C++ QRhiResourceUpdateBatchPrivate of its own, which Python owns,
    holding what this one holds.
    """
    return QRhiResourceUpdateBatchPrivate(self)

  def __deepcopy__(self, memo: dict) -> QRhiResourceUpdateBatchPrivate:
    """As '__copy__': C++ copies a QRhiResourceUpdateBatchPrivate whole."""
    return QRhiResourceUpdateBatchPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiResourceUpdateBatchPrivate::QRhiResourceUpdateBatchPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiresourceupdatebatchprivate.html
    """
    #  QRhiResourceUpdateBatchPrivate::QRhiResourceUpdateBatchPrivate()
    self._noteCreation(
        QRhiResourceUpdateBatchPrivate, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN30QRhiResourceUpdateBatchPrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QRhiResourceUpdateBatchPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QRhiResourceUpdateBatchPrivate::QRhiResourceUpdateBatchPrivate(const
    QRhiResourceUpdateBatchPrivate &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiresourceupdatebatchprivate.html

    Parameters
    ----------

    other : QRhiResourceUpdateBatchPrivate
      Passed on as a value: Qt reads the C++ QRhiResourceUpdateBatchPrivate,
      which stays Python's own.
    """
    #  QRhiResourceUpdateBatchPrivate::QRhiResourceUpdateBatchPrivate(const
    #      QRhiResourceUpdateBatchPrivate &other)
    self._noteCreation(
        QRhiResourceUpdateBatchPrivate, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN30QRhiResourceUpdateBatchPrivateC1ERKS_',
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

  def free(self) -> None:
    """
    Calls Qt's 'void QRhiResourceUpdateBatchPrivate::free()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiresourceupdatebatchprivate.html#free
    """
    #  void QRhiResourceUpdateBatchPrivate::free()
    self.uglySide.call('ritual_ZN30QRhiResourceUpdateBatchPrivate4freeEv')

  @overload(THIS)
  @overload(NoneType)
  def merge(self, other: Optional[QRhiResourceUpdateBatchPrivate]) -> None:
    """
    Calls Qt's 'void
    QRhiResourceUpdateBatchPrivate::merge(QRhiResourceUpdateBatchPrivate
    *other)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiresourceupdatebatchprivate.html#merge

    Parameters
    ----------

    other : Optional[QRhiResourceUpdateBatchPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiResourceUpdateBatchPrivate::merge(
    #      QRhiResourceUpdateBatchPrivate *other)
    self.uglySide.call(
        'ritual_ZN30QRhiResourceUpdateBatchPrivate5mergeEPS_',
        self._addressOf(other),
    )

  def trimOpLists(self) -> None:
    """
    Calls Qt's 'void QRhiResourceUpdateBatchPrivate::trimOpLists()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiresourceupdatebatchprivate.html#trimOpLists
    """
    #  void QRhiResourceUpdateBatchPrivate::trimOpLists()
    self.uglySide.call(
        'ritual_ZN30QRhiResourceUpdateBatchPrivate11trimOpListsEv',
    )
