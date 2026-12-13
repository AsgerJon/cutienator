//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qobject.h, Qt 6.12.0. Changes made here are lost, save the
//  Cute++ class CuteQObjectData and ritual_ZN11QObjectDataC1Ev, added by
//  hand on 2026-12-12 for QObjectData.__init__, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <QtCore/qglobal.h>
#if !defined(QT_NO_QOBJECT)
#include <QtCore/qobject.h>
#include <QtCore/qatomic.h>
#include <QtCore/qbindingstorage.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetatype.h>

//  QObjectData::~QObjectData()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QObjectDataD1Ev(QObjectData *self) {
  delete self;
}

#if !(QT_CORE_REMOVED_SINCE(6, 9) && defined(Q_COMPILER_MANGLES_RETURN_TYPE))
//  const QMetaObject *QObjectData::dynamicMetaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11QObjectData17dynamicMetaObjectEv(
    const QObjectData *self) {
  return self->dynamicMetaObject();
}
#endif

//  reads the data member QObject * QObjectData::q_ptr
extern "C" Q_DECL_EXPORT
QObject *ritual_get_11QObjectData5q_ptr(QObjectData *self) {
  return self->q_ptr;
}

//  writes the data member QObject * QObjectData::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_11QObjectData5q_ptr(QObjectData *self, QObject *value) {
  self->q_ptr = value;
}

//  reads the data member QObject * QObjectData::parent
extern "C" Q_DECL_EXPORT
QObject *ritual_get_11QObjectData6parent(QObjectData *self) {
  return self->parent;
}

//  writes the data member QObject * QObjectData::parent
extern "C" Q_DECL_EXPORT
void ritual_set_11QObjectData6parent(QObjectData *self, QObject *value) {
  self->parent = value;
}

//  reads the data member QObjectList QObjectData::children
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_get_11QObjectData8children(QObjectData *self) {
  return &self->children;
}

//  writes the data member QObjectList QObjectData::children
extern "C" Q_DECL_EXPORT
void ritual_set_11QObjectData8children(
    QObjectData *self,
    const QList<QObject *> *value) {
  self->children = *value;
}

//  reads the data member uint QObjectData::isWidget
extern "C" Q_DECL_EXPORT
uint ritual_get_11QObjectData8isWidget(QObjectData *self) {
  return self->isWidget;
}

//  writes the data member uint QObjectData::isWidget
extern "C" Q_DECL_EXPORT
void ritual_set_11QObjectData8isWidget(QObjectData *self, uint value) {
  self->isWidget = value;
}

//  reads the data member uint QObjectData::blockSig
extern "C" Q_DECL_EXPORT
uint ritual_get_11QObjectData8blockSig(QObjectData *self) {
  return self->blockSig;
}

//  writes the data member uint QObjectData::blockSig
extern "C" Q_DECL_EXPORT
void ritual_set_11QObjectData8blockSig(QObjectData *self, uint value) {
  self->blockSig = value;
}

//  reads the data member uint QObjectData::wasDeleted
extern "C" Q_DECL_EXPORT
uint ritual_get_11QObjectData10wasDeleted(QObjectData *self) {
  return self->wasDeleted;
}

//  writes the data member uint QObjectData::wasDeleted
extern "C" Q_DECL_EXPORT
void ritual_set_11QObjectData10wasDeleted(QObjectData *self, uint value) {
  self->wasDeleted = value;
}

//  reads the data member uint QObjectData::isDeletingChildren
extern "C" Q_DECL_EXPORT
uint ritual_get_11QObjectData18isDeletingChildren(QObjectData *self) {
  return self->isDeletingChildren;
}

//  writes the data member uint QObjectData::isDeletingChildren
extern "C" Q_DECL_EXPORT
void ritual_set_11QObjectData18isDeletingChildren(
    QObjectData *self,
    uint value) {
  self->isDeletingChildren = value;
}

//  reads the data member uint QObjectData::sendChildEvents
extern "C" Q_DECL_EXPORT
uint ritual_get_11QObjectData15sendChildEvents(QObjectData *self) {
  return self->sendChildEvents;
}

//  writes the data member uint QObjectData::sendChildEvents
extern "C" Q_DECL_EXPORT
void ritual_set_11QObjectData15sendChildEvents(
    QObjectData *self,
    uint value) {
  self->sendChildEvents = value;
}

//  reads the data member uint QObjectData::receiveChildEvents
extern "C" Q_DECL_EXPORT
uint ritual_get_11QObjectData18receiveChildEvents(QObjectData *self) {
  return self->receiveChildEvents;
}

//  writes the data member uint QObjectData::receiveChildEvents
extern "C" Q_DECL_EXPORT
void ritual_set_11QObjectData18receiveChildEvents(
    QObjectData *self,
    uint value) {
  self->receiveChildEvents = value;
}

//  reads the data member uint QObjectData::isWindow
extern "C" Q_DECL_EXPORT
uint ritual_get_11QObjectData8isWindow(QObjectData *self) {
  return self->isWindow;
}

//  writes the data member uint QObjectData::isWindow
extern "C" Q_DECL_EXPORT
void ritual_set_11QObjectData8isWindow(QObjectData *self, uint value) {
  self->isWindow = value;
}

//  reads the data member uint QObjectData::deleteLaterCalled
extern "C" Q_DECL_EXPORT
uint ritual_get_11QObjectData17deleteLaterCalled(QObjectData *self) {
  return self->deleteLaterCalled;
}

//  writes the data member uint QObjectData::deleteLaterCalled
extern "C" Q_DECL_EXPORT
void ritual_set_11QObjectData17deleteLaterCalled(
    QObjectData *self,
    uint value) {
  self->deleteLaterCalled = value;
}

//  reads the data member uint QObjectData::isQuickItem
extern "C" Q_DECL_EXPORT
uint ritual_get_11QObjectData11isQuickItem(QObjectData *self) {
  return self->isQuickItem;
}

//  writes the data member uint QObjectData::isQuickItem
extern "C" Q_DECL_EXPORT
void ritual_set_11QObjectData11isQuickItem(QObjectData *self, uint value) {
  self->isQuickItem = value;
}

//  reads the data member uint QObjectData::willBeWidget
extern "C" Q_DECL_EXPORT
uint ritual_get_11QObjectData12willBeWidget(QObjectData *self) {
  return self->willBeWidget;
}

//  writes the data member uint QObjectData::willBeWidget
extern "C" Q_DECL_EXPORT
void ritual_set_11QObjectData12willBeWidget(QObjectData *self, uint value) {
  self->willBeWidget = value;
}

//  reads the data member uint QObjectData::wasWidget
extern "C" Q_DECL_EXPORT
uint ritual_get_11QObjectData9wasWidget(QObjectData *self) {
  return self->wasWidget;
}

//  writes the data member uint QObjectData::wasWidget
extern "C" Q_DECL_EXPORT
void ritual_set_11QObjectData9wasWidget(QObjectData *self, uint value) {
  self->wasWidget = value;
}

//  reads the data member uint QObjectData::receiveParentEvents
extern "C" Q_DECL_EXPORT
uint ritual_get_11QObjectData19receiveParentEvents(QObjectData *self) {
  return self->receiveParentEvents;
}

//  writes the data member uint QObjectData::receiveParentEvents
extern "C" Q_DECL_EXPORT
void ritual_set_11QObjectData19receiveParentEvents(
    QObjectData *self,
    uint value) {
  self->receiveParentEvents = value;
}

//  reads the data member uint QObjectData::unused
extern "C" Q_DECL_EXPORT
uint ritual_get_11QObjectData6unused(QObjectData *self) {
  return self->unused;
}

//  writes the data member uint QObjectData::unused
extern "C" Q_DECL_EXPORT
void ritual_set_11QObjectData6unused(QObjectData *self, uint value) {
  self->unused = value;
}

//  reads the data member QAtomicInt QObjectData::postedEvents
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_11QObjectData12postedEvents(QObjectData *self) {
  return &self->postedEvents;
}

//  writes the data member QAtomicInt QObjectData::postedEvents
extern "C" Q_DECL_EXPORT
void ritual_set_11QObjectData12postedEvents(
    QObjectData *self,
    const QAtomicInt *value) {
  self->postedEvents = *value;
}

//  reads the data member QBindingStorage QObjectData::bindingStorage
extern "C" Q_DECL_EXPORT
QBindingStorage *ritual_get_11QObjectData14bindingStorage(
    QObjectData *self) {
  return &self->bindingStorage;
}

//  writes the data member QBindingStorage QObjectData::bindingStorage
extern "C" Q_DECL_EXPORT
void ritual_set_11QObjectData14bindingStorage(
    QObjectData *self,
    const QBindingStorage *value) {
  self->bindingStorage = *value;
}

//  the QMetaType of QObjectData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QObjectData() {
  return new QMetaType(QMetaType::fromType<QObjectData>());
}

//  Added by hand on 2026-12-12, for QObjectData.__init__: the Cute++ class
//  of QObjectData, a QObjectData Python can make. Qt's QObjectData is
//  abstract by its destructor alone, 'virtual ~QObjectData() = 0;', which
//  Qt defines all the same, in qobject.cpp; this class declares one of its
//  own, which runs Qt's. It has no other function to fill in.
class CuteQObjectData : public QObjectData {
public:
  ~CuteQObjectData() override = default;
};

//  QObjectData::QObjectData(), written by hand on 2026-12-12: a
//  CuteQObjectData, made with '()'. Qt's constructor is '= default' and
//  gives the pointers and the bits no value; made so, every one of them
//  starts as 0 (nullptr, false), and 'children', 'postedEvents' and
//  'bindingStorage' are made by their own constructors.
extern "C" Q_DECL_EXPORT
QObjectData *ritual_ZN11QObjectDataC1Ev() {
  return new CuteQObjectData();
}

#endif  // !defined(QT_NO_QOBJECT)
