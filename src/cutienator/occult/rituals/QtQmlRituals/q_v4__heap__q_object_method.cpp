//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4qobjectwrapper_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4qobjectwrapper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  void QV4::Heap::QObjectMethod::markObjects(Heap::Base *b, MarkStack
//      *stack)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap13QObjectMethod11markObjectsEPNS0_4BaseEPNS_9MarkStackE(
    QV4::Heap::Base *b,
    QV4::MarkStack *stack) {
  QV4::Heap::QObjectMethod::markObjects(b, stack);
}

//  void QV4::Heap::QObjectMethod::init(QV4::ExecutionEngine *engine, Object
//      *wrapper, int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap13QObjectMethod4initEPNS_15ExecutionEngineEPNS0_6ObjectEi(
    QV4::Heap::QObjectMethod *self,
    QV4::ExecutionEngine *engine,
    QV4::Heap::Object *wrapper,
    int index) {
  self->init(engine, wrapper, index);
}

//  void QV4::Heap::QObjectMethod::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap13QObjectMethod7destroyEv(
    QV4::Heap::QObjectMethod *self) {
  self->destroy();
}

//  void QV4::Heap::QObjectMethod::ensureMethodsCache(const QMetaObject
//      *thisMeta)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap13QObjectMethod18ensureMethodsCacheEPK11QMetaObject(
    QV4::Heap::QObjectMethod *self,
    const QMetaObject *thisMeta) {
  self->ensureMethodsCache(thisMeta);
}

//  QString QV4::Heap::QObjectMethod::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK3QV44Heap13QObjectMethod4nameEv(
    const QV4::Heap::QObjectMethod *self) {
  return new QString(self->name());
}

//  const QMetaObject *QV4::Heap::QObjectMethod::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK3QV44Heap13QObjectMethod10metaObjectEv(
    const QV4::Heap::QObjectMethod *self) {
  return self->metaObject();
}

//  QObject *QV4::Heap::QObjectMethod::object() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK3QV44Heap13QObjectMethod6objectEv(
    const QV4::Heap::QObjectMethod *self) {
  return self->object();
}

//  bool QV4::Heap::QObjectMethod::isDetached() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV44Heap13QObjectMethod10isDetachedEv(
    const QV4::Heap::QObjectMethod *self) {
  return self->isDetached();
}

//  bool QV4::Heap::QObjectMethod::isAttachedTo(QObject *o) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV44Heap13QObjectMethod12isAttachedToEP7QObject(
    const QV4::Heap::QObjectMethod *self,
    QObject *o) {
  return self->isAttachedTo(o);
}

//  QV4::Heap::QObjectMethod::ThisObjectMode
//      QV4::Heap::QObjectMethod::checkThisObject(const QMetaObject
//      *thisMeta) const
extern "C" Q_DECL_EXPORT
QV4::Heap::QObjectMethod::ThisObjectMode ritual_ZNK3QV44Heap13QObjectMethod15checkThisObjectEPK11QMetaObject(
    const QV4::Heap::QObjectMethod *self,
    const QMetaObject *thisMeta) {
  return self->checkThisObject(thisMeta);
}

//  QV4::Heap::QObjectMethod as the QV4::Heap::QObjectMethodData it is built
//      on
extern "C" Q_DECL_EXPORT
QV4::Heap::QObjectMethodData *ritual_cast_QV4_Heap_QObjectMethod_QV4_Heap_QObjectMethodData(
    QV4::Heap::QObjectMethod *self) {
  return static_cast<QV4::Heap::QObjectMethodData *>(self);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQmlPropertyData *
//      QV4::Heap::QObjectMethod::methods
extern "C" Q_DECL_EXPORT
QQmlPropertyData *ritual_get_3QV44Heap13QObjectMethod7methods(
    QV4::Heap::QObjectMethod *self) {
  return self->methods;
}

//  writes the data member QQmlPropertyData *
//      QV4::Heap::QObjectMethod::methods
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap13QObjectMethod7methods(
    QV4::Heap::QObjectMethod *self,
    QQmlPropertyData *value) {
  self->methods = value;
}

//  reads the data member int QV4::Heap::QObjectMethod::methodCount
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Heap13QObjectMethod11methodCount(
    QV4::Heap::QObjectMethod *self) {
  return self->methodCount;
}

//  writes the data member int QV4::Heap::QObjectMethod::methodCount
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap13QObjectMethod11methodCount(
    QV4::Heap::QObjectMethod *self,
    int value) {
  self->methodCount = value;
}

//  reads the data member int QV4::Heap::QObjectMethod::index
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Heap13QObjectMethod5index(
    QV4::Heap::QObjectMethod *self) {
  return self->index;
}

//  writes the data member int QV4::Heap::QObjectMethod::index
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap13QObjectMethod5index(
    QV4::Heap::QObjectMethod *self,
    int value) {
  self->index = value;
}
