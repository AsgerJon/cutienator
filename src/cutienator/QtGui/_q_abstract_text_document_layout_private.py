"""
QAbstractTextDocumentLayoutPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qabstracttextdocumentlayout_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QAbstractTextDocumentLayoutPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject, QSizeF
  from . import QAbstractTextDocumentLayout, QTextDocument
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractTextDocumentLayout = WAIT['QAbstractTextDocumentLayout']
  QObject = WAIT['QObject']
  QTextDocument = WAIT['QTextDocument']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractTextDocumentLayoutPrivate(QObjectPrivate):
  """
  The cute side of Qt's QAbstractTextDocumentLayoutPrivate: a plain Python
  object standing in front of one C++ QAbstractTextDocumentLayoutPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QAbstractTextDocumentLayoutPrivate is built on Qt's QObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractTextDocumentLayoutPrivate that has a ritual
  and that Python can call so far, 7 names in all: 'q_func', 'setDocument',
  'get', 'hasHandlers', '_q_dynamicPageCountSlot',
  '_q_dynamicDocumentSizeSlot', '_q_handlerDestroyed'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QAbstractTextDocumentLayoutPrivate that Python can read are attributes, 4
  in all: 'handlers', 'paintDevice', 'document', 'docPrivate'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAbstractTextDocumentLayout
    *QAbstractTextDocumentLayoutPrivate::q_func() const': takes in Python
    what 'QAbstractTextDocumentLayout
    *QAbstractTextDocumentLayoutPrivate::q_func()' takes.
  - Qt's
    'QAbstractTextDocumentLayoutPrivate::~QAbstractTextDocumentLayoutPrivate(
    )': the destructor: Python never removes a C++
    QAbstractTextDocumentLayoutPrivate.

  What to expect
  --------------

  - The C++ QAbstractTextDocumentLayoutPrivate is created at the first use,
    not by 'QAbstractTextDocumentLayoutPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractTextDocumentLayoutPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QAbstractTextDocumentLayout)
  @overload(NoneType)
  def get(
      layout: Optional[QAbstractTextDocumentLayout],
  ) -> Optional[QAbstractTextDocumentLayoutPrivate]:
    """
    Calls Qt's 'QAbstractTextDocumentLayoutPrivate
    *QAbstractTextDocumentLayoutPrivate::get(QAbstractTextDocumentLayout
    *layout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayoutprivate.html#get

    Parameters
    ----------

    layout : Optional[QAbstractTextDocumentLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QAbstractTextDocumentLayoutPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractTextDocumentLayoutPrivate
    #      *QAbstractTextDocumentLayoutPrivate::get(
    #      QAbstractTextDocumentLayout *layout)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN34QAbstractTextDocumentLayoutPrivate3getEP27QAbstractText'
        'DocumentLayout',
        CuteMixin._addressOf(layout),
    )
    return QAbstractTextDocumentLayoutPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractTextDocumentLayoutPrivate'

  #  A C++ QAbstractTextDocumentLayoutPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractTextDocumentLayoutPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractTextDocumentLayoutPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  handlers = Field()
  paintDevice = Field()
  document = Field()
  docPrivate = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @handlers.GET
  def _getHandlers(self) -> QHash[int, QTextObjectHandler]:
    """
    Reads Qt's data member 'HandlerHash
    QAbstractTextDocumentLayoutPrivate::handlers' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QAbstractTextDocumentLayoutPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member HandlerHash
    #      QAbstractTextDocumentLayoutPrivate::handlers
    address = self.uglySide.call(
        'ritual_get_34QAbstractTextDocumentLayoutPrivate8handlers',
    )
    from . import QTextObjectHandler
    return QHash[int, QTextObjectHandler]._cuteInside(address, self)

  @paintDevice.GET
  def _getPaintDevice(self) -> Optional[QPaintDevice]:
    """
    Reads Qt's data member 'QPaintDevice *
    QAbstractTextDocumentLayoutPrivate::paintDevice'.
    """
    #  reads the data member QPaintDevice *
    #      QAbstractTextDocumentLayoutPrivate::paintDevice
    address = self.uglySide.call(
        'ritual_get_34QAbstractTextDocumentLayoutPrivate11paintDevice',
    )
    from . import QPaintDevice
    return QPaintDevice._cuteAt(address)

  @document.GET
  def _getDocument(self) -> Optional[QTextDocument]:
    """
    Reads Qt's data member 'QTextDocument *
    QAbstractTextDocumentLayoutPrivate::document'.
    """
    #  reads the data member QTextDocument *
    #      QAbstractTextDocumentLayoutPrivate::document
    address = self.uglySide.call(
        'ritual_get_34QAbstractTextDocumentLayoutPrivate8document',
    )
    from . import QTextDocument
    return QTextDocument._cuteAt(address)

  @docPrivate.GET
  def _getDocPrivate(self) -> Optional[QTextDocumentPrivate]:
    """
    Reads Qt's data member 'QTextDocumentPrivate *
    QAbstractTextDocumentLayoutPrivate::docPrivate'.
    """
    #  reads the data member QTextDocumentPrivate *
    #      QAbstractTextDocumentLayoutPrivate::docPrivate
    address = self.uglySide.call(
        'ritual_get_34QAbstractTextDocumentLayoutPrivate10docPrivate',
    )
    from . import QTextDocumentPrivate
    return QTextDocumentPrivate._cuteAt(address)

  def hasHandlers(self) -> bool:
    """
    Calls Qt's 'bool QAbstractTextDocumentLayoutPrivate::hasHandlers()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayoutprivate.html
    """
    #  bool QAbstractTextDocumentLayoutPrivate::hasHandlers() const
    return self.uglySide.call(
        'ritual_ZNK34QAbstractTextDocumentLayoutPrivate11hasHandlersEv',
    )

  def _q_dynamicPageCountSlot(self) -> int:
    """
    Calls Qt's 'int
    QAbstractTextDocumentLayoutPrivate::_q_dynamicPageCountSlot() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayoutprivate.html
    """
    #  int QAbstractTextDocumentLayoutPrivate::_q_dynamicPageCountSlot()
    #      const
    return self.uglySide.call(
        'ritual_ZNK34QAbstractTextDocumentLayoutPrivate23_q_dynamicPageCoun'
        'tSlotEv',
    )

  def _q_dynamicDocumentSizeSlot(self) -> QSizeF:
    """
    Calls Qt's 'QSizeF
    QAbstractTextDocumentLayoutPrivate::_q_dynamicDocumentSizeSlot() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayoutprivate.html

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF
    #      QAbstractTextDocumentLayoutPrivate::_q_dynamicDocumentSizeSlot()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK34QAbstractTextDocumentLayoutPrivate26_q_dynamicDocument'
        'SizeSlotEv',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @handlers.SET
  def _setHandlers(self, value: QHash[int, QTextObjectHandler]) -> None:
    """
    Writes Qt's data member 'HandlerHash
    QAbstractTextDocumentLayoutPrivate::handlers'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QTextObjectHandler
    if isinstance(value, (list, tuple)):
      value = QHash[int, QTextObjectHandler](value)
    if not isinstance(value, QHash[int, QTextObjectHandler]):
      raise TypeException('handlers', value, QHash[int, QTextObjectHandler])
    #  writes the data member HandlerHash
    #      QAbstractTextDocumentLayoutPrivate::handlers
    self.uglySide.call(
        'ritual_set_34QAbstractTextDocumentLayoutPrivate8handlers',
        self._valueOf(value),
    )

  @paintDevice.SET
  def _setPaintDevice(self, value: QPaintDevice) -> None:
    """
    Writes Qt's data member 'QPaintDevice *
    QAbstractTextDocumentLayoutPrivate::paintDevice'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QPaintDevice
    if not isinstance(value, (QPaintDevice, NoneType)):
      raise TypeException('paintDevice', value, QPaintDevice, NoneType)
    #  writes the data member QPaintDevice *
    #      QAbstractTextDocumentLayoutPrivate::paintDevice
    self.uglySide.call(
        'ritual_set_34QAbstractTextDocumentLayoutPrivate11paintDevice',
        self._addressOf(value, 'QPaintDevice'),
    )

  @document.SET
  def _setDocument(self, value: QTextDocument) -> None:
    """
    Writes Qt's data member 'QTextDocument *
    QAbstractTextDocumentLayoutPrivate::document'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QTextDocument
    if not isinstance(value, (QTextDocument, NoneType)):
      raise TypeException('document', value, QTextDocument, NoneType)
    #  writes the data member QTextDocument *
    #      QAbstractTextDocumentLayoutPrivate::document
    self.uglySide.call(
        'ritual_set_34QAbstractTextDocumentLayoutPrivate8document',
        self._addressOf(value),
    )

  @docPrivate.SET
  def _setDocPrivate(self, value: QTextDocumentPrivate) -> None:
    """
    Writes Qt's data member 'QTextDocumentPrivate *
    QAbstractTextDocumentLayoutPrivate::docPrivate'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QTextDocumentPrivate
    if not isinstance(value, (QTextDocumentPrivate, NoneType)):
      raise TypeException(
          'docPrivate', value, QTextDocumentPrivate, NoneType)
    #  writes the data member QTextDocumentPrivate *
    #      QAbstractTextDocumentLayoutPrivate::docPrivate
    self.uglySide.call(
        'ritual_set_34QAbstractTextDocumentLayoutPrivate10docPrivate',
        self._addressOf(value),
    )

  @overload(QTextDocument)
  @overload(NoneType)
  def setDocument(self, doc: Optional[QTextDocument]) -> None:
    """
    Calls Qt's 'void
    QAbstractTextDocumentLayoutPrivate::setDocument(QTextDocument *doc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayoutprivate.html

    Parameters
    ----------

    doc : Optional[QTextDocument]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractTextDocumentLayoutPrivate::setDocument(QTextDocument
    #      *doc)
    self.uglySide.call(
        'ritual_ZN34QAbstractTextDocumentLayoutPrivate11setDocumentEP13QTex'
        'tDocument',
        self._addressOf(doc),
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
    'QAbstractTextDocumentLayoutPrivate::QAbstractTextDocumentLayoutPrivate(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayoutprivate.html
    """
    #  QAbstractTextDocumentLayoutPrivate::
    #      QAbstractTextDocumentLayoutPrivate()
    self._noteCreation(
        QAbstractTextDocumentLayoutPrivate, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN34QAbstractTextDocumentLayoutPrivateC1Ev',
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

  def q_func(self) -> Optional[QAbstractTextDocumentLayout]:
    """
    Calls Qt's 'QAbstractTextDocumentLayout
    *QAbstractTextDocumentLayoutPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayoutprivate.html#q_func

    Returns
    -------

    Optional[QAbstractTextDocumentLayout]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractTextDocumentLayout
    #      *QAbstractTextDocumentLayoutPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN34QAbstractTextDocumentLayoutPrivate6q_funcEv',
    )
    from . import QAbstractTextDocumentLayout
    return QAbstractTextDocumentLayout._cuteAt(address)

  @overload(QObject)
  @overload(NoneType)
  def _q_handlerDestroyed(self, obj: Optional[QObject]) -> None:
    """
    Calls Qt's 'void
    QAbstractTextDocumentLayoutPrivate::_q_handlerDestroyed(QObject *obj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayoutprivate.html

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractTextDocumentLayoutPrivate::_q_handlerDestroyed(QObject
    #      *obj)
    self.uglySide.call(
        'ritual_ZN34QAbstractTextDocumentLayoutPrivate19_q_handlerDestroyed'
        'EP7QObject',
        self._addressOf(obj, 'QObject'),
    )
