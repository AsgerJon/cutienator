//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qobject_p_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qobject_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QObjectPrivate::TaggedSignalVector::TaggedSignalVector()
extern "C" Q_DECL_EXPORT
QObjectPrivate::TaggedSignalVector *ritual_ZN14QObjectPrivate18TaggedSignalVectorC1Ev() {
  return new QObjectPrivate::TaggedSignalVector();
}

//  QObjectPrivate::TaggedSignalVector::TaggedSignalVector(std::nullptr_t a0)
extern "C" Q_DECL_EXPORT
QObjectPrivate::TaggedSignalVector *ritual_ZN14QObjectPrivate18TaggedSignalVectorC1EDn() {
  return new QObjectPrivate::TaggedSignalVector(nullptr);
}

//  QObjectPrivate::TaggedSignalVector::TaggedSignalVector(Connection *v)
extern "C" Q_DECL_EXPORT
QObjectPrivate::TaggedSignalVector *ritual_ZN14QObjectPrivate18TaggedSignalVectorC1EPNS_10ConnectionE(
    QObjectPrivate::Connection *v) {
  return new QObjectPrivate::TaggedSignalVector(v);
}

//  QObjectPrivate::TaggedSignalVector::TaggedSignalVector(SignalVector *v)
extern "C" Q_DECL_EXPORT
QObjectPrivate::TaggedSignalVector *ritual_ZN14QObjectPrivate18TaggedSignalVectorC1EPNS_12SignalVectorE(
    QObjectPrivate::SignalVector *v) {
  return new QObjectPrivate::TaggedSignalVector(v);
}

//  SignalVector *QObjectPrivate::TaggedSignalVector::operator
//      QObjectPrivate::SignalVector *() const
extern "C" Q_DECL_EXPORT
QObjectPrivate::SignalVector *ritual_ZNK14QObjectPrivate18TaggedSignalVectorcvPNS_12SignalVectorEEv(
    const QObjectPrivate::TaggedSignalVector *self) {
  return self->operator QObjectPrivate::SignalVector *();
}

//  Connection *QObjectPrivate::TaggedSignalVector::operator
//      QObjectPrivate::Connection *() const
extern "C" Q_DECL_EXPORT
QObjectPrivate::Connection *ritual_ZNK14QObjectPrivate18TaggedSignalVectorcvPNS_10ConnectionEEv(
    const QObjectPrivate::TaggedSignalVector *self) {
  return self->operator QObjectPrivate::Connection *();
}

//  uintptr_t QObjectPrivate::TaggedSignalVector::operator unsigned long()
//      const
extern "C" Q_DECL_EXPORT
unsigned long long ritual_ZNK14QObjectPrivate18TaggedSignalVectorcvmEv(
    const QObjectPrivate::TaggedSignalVector *self) {
  return self->operator uintptr_t();
}

//  QObjectPrivate::TaggedSignalVector::~TaggedSignalVector()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QObjectPrivate18TaggedSignalVectorD1Ev(
    QObjectPrivate::TaggedSignalVector *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QObjectPrivate::TaggedSignalVector::TaggedSignalVector(const
//      QObjectPrivate::TaggedSignalVector &other)
extern "C" Q_DECL_EXPORT
QObjectPrivate::TaggedSignalVector *ritual_ZN14QObjectPrivate18TaggedSignalVectorC1ERKS0_(
    const QObjectPrivate::TaggedSignalVector *other) {
  return new QObjectPrivate::TaggedSignalVector(*other);
}

//  reads the data member quintptr QObjectPrivate::TaggedSignalVector::c
extern "C" Q_DECL_EXPORT
quintptr ritual_get_14QObjectPrivate18TaggedSignalVector1c(
    QObjectPrivate::TaggedSignalVector *self) {
  return self->c;
}

//  writes the data member quintptr QObjectPrivate::TaggedSignalVector::c
extern "C" Q_DECL_EXPORT
void ritual_set_14QObjectPrivate18TaggedSignalVector1c(
    QObjectPrivate::TaggedSignalVector *self,
    quintptr value) {
  self->c = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QObjectPrivate::TaggedSignalVector, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QObjectPrivate_TaggedSignalVector() {
  return new QMetaType(QMetaType::fromType<QObjectPrivate::TaggedSignalVector>());
}
