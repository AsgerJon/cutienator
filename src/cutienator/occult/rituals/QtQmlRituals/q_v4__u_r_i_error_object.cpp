//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4errorobject_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4errorobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Object *QV4::URIErrorObject::defaultPrototype(QV4::ExecutionEngine
//      *e)
extern "C" Q_DECL_EXPORT
QV4::Object *ritual_ZN3QV414URIErrorObject16defaultPrototypeEPNS_15ExecutionEngineE(
    QV4::ExecutionEngine *e) {
  return QV4::URIErrorObject::defaultPrototype(e);
}

//  const Data *QV4::URIErrorObject::d() const
extern "C" Q_DECL_EXPORT
const QV4::URIErrorObject::Data *ritual_ZNK3QV414URIErrorObject1dEv(
    const QV4::URIErrorObject *self) {
  return self->d();
}

//  Data *QV4::URIErrorObject::d()
extern "C" Q_DECL_EXPORT
QV4::URIErrorObject::Data *ritual_ZN3QV414URIErrorObject1dEv(
    QV4::URIErrorObject *self) {
  return self->d();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::URIErrorObject, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_URIErrorObject() {
  return new QMetaType(QMetaType::fromType<QV4::URIErrorObject>());
}
