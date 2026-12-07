//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qvariant.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qvariant.h>

//  QVariant::CborValueStandIn::CborValueStandIn()
extern "C" Q_DECL_EXPORT
QVariant::CborValueStandIn *ritual_ZN8QVariant16CborValueStandInC1Ev() {
  return new QVariant::CborValueStandIn();
}

//  reads the data member qint64 QVariant::CborValueStandIn::n
extern "C" Q_DECL_EXPORT
qint64 ritual_get_8QVariant16CborValueStandIn1n(
    QVariant::CborValueStandIn *self) {
  return self->n;
}

//  writes the data member qint64 QVariant::CborValueStandIn::n
extern "C" Q_DECL_EXPORT
void ritual_set_8QVariant16CborValueStandIn1n(
    QVariant::CborValueStandIn *self,
    qint64 value) {
  self->n = value;
}

//  reads the data member void * QVariant::CborValueStandIn::c
extern "C" Q_DECL_EXPORT
void *ritual_get_8QVariant16CborValueStandIn1c(
    QVariant::CborValueStandIn *self) {
  return self->c;
}

//  writes the data member void * QVariant::CborValueStandIn::c
extern "C" Q_DECL_EXPORT
void ritual_set_8QVariant16CborValueStandIn1c(
    QVariant::CborValueStandIn *self,
    void *value) {
  self->c = value;
}

//  reads the data member int QVariant::CborValueStandIn::t
extern "C" Q_DECL_EXPORT
int ritual_get_8QVariant16CborValueStandIn1t(
    QVariant::CborValueStandIn *self) {
  return self->t;
}

//  writes the data member int QVariant::CborValueStandIn::t
extern "C" Q_DECL_EXPORT
void ritual_set_8QVariant16CborValueStandIn1t(
    QVariant::CborValueStandIn *self,
    int value) {
  self->t = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QVariant::CborValueStandIn::~CborValueStandIn()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QVariant16CborValueStandInD1Ev(
    QVariant::CborValueStandIn *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QVariant::CborValueStandIn, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVariant_CborValueStandIn() {
  return new QMetaType(QMetaType::fromType<QVariant::CborValueStandIn>());
}
