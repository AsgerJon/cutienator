//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4qobjectwrapper_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4qobjectwrapper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  const QV4::VTable *QV4::QmlSignalHandler::staticVTable()
extern "C" Q_DECL_EXPORT
const QV4::VTable *ritual_ZN3QV416QmlSignalHandler12staticVTableEv() {
  return QV4::QmlSignalHandler::staticVTable();
}

//  void QV4::QmlSignalHandler::__dataTest()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV416QmlSignalHandler10__dataTestEv(
    QV4::QmlSignalHandler *self) {
  self->__dataTest();
}

//  QV4::Heap::QmlSignalHandler *QV4::QmlSignalHandler::d_unchecked() const
extern "C" Q_DECL_EXPORT
QV4::Heap::QmlSignalHandler *ritual_ZNK3QV416QmlSignalHandler11d_uncheckedEv(
    const QV4::QmlSignalHandler *self) {
  return self->d_unchecked();
}

//  QV4::Heap::QmlSignalHandler *QV4::QmlSignalHandler::d() const
extern "C" Q_DECL_EXPORT
QV4::Heap::QmlSignalHandler *ritual_ZNK3QV416QmlSignalHandler1dEv(
    const QV4::QmlSignalHandler *self) {
  return self->d();
}

//  QV4::Object *QV4::QmlSignalHandler::defaultPrototype(QV4::ExecutionEngine
//      *e)
extern "C" Q_DECL_EXPORT
QV4::Object *ritual_ZN3QV416QmlSignalHandler16defaultPrototypeEPNS_15ExecutionEngineE(
    QV4::ExecutionEngine *e) {
  return QV4::QmlSignalHandler::defaultPrototype(e);
}

//  void QV4::QmlSignalHandler::virtualDestroy(QV4::Heap::Base *b)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV416QmlSignalHandler14virtualDestroyEPNS_4Heap4BaseE(
    QV4::Heap::Base *b) {
  QV4::QmlSignalHandler::virtualDestroy(b);
}

//  int QV4::QmlSignalHandler::signalIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK3QV416QmlSignalHandler11signalIndexEv(
    const QV4::QmlSignalHandler *self) {
  return self->signalIndex();
}

//  QObject *QV4::QmlSignalHandler::object() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK3QV416QmlSignalHandler6objectEv(
    const QV4::QmlSignalHandler *self) {
  return self->object();
}

//  ReturnedValue QV4::QmlSignalHandler::call(const Value *thisObject, const
//      Value *argv, int argc) const
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZNK3QV416QmlSignalHandler4callEPKNS_5ValueES3_i(
    const QV4::QmlSignalHandler *self,
    const QV4::Value *thisObject,
    const QV4::Value *argv,
    int argc) {
  return self->call(thisObject, argv, argc);
}

//  void QV4::QmlSignalHandler::initProto(ExecutionEngine *v4)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV416QmlSignalHandler9initProtoEPNS_15ExecutionEngineE(
    QV4::ExecutionEngine *v4) {
  QV4::QmlSignalHandler::initProto(v4);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::QmlSignalHandler, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_QmlSignalHandler() {
  return new QMetaType(QMetaType::fromType<QV4::QmlSignalHandler>());
}
