//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/abstractintrospection_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/abstractintrospection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QDesignerIntrospectionInterface::~QDesignerIntrospectionInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QDesignerIntrospectionInterfaceD1Ev(
    QDesignerIntrospectionInterface *self) {
  delete self;
}

//  const QDesignerMetaObjectInterface
//      *QDesignerIntrospectionInterface::metaObject(const QObject *object)
//      const
extern "C" Q_DECL_EXPORT
const QDesignerMetaObjectInterface *ritual_ZNK31QDesignerIntrospectionInterface10metaObjectEPK7QObject(
    const QDesignerIntrospectionInterface *self,
    const QObject *object) {
  return self->metaObject(object);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QDesignerIntrospectionInterface, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDesignerIntrospectionInterface() {
  return new QMetaType(QMetaType::fromType<QDesignerIntrospectionInterface>());
}
