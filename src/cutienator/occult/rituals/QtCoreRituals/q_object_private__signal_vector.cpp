//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qobject_p_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qobject_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  ConnectionList &QObjectPrivate::SignalVector::at(int i)
extern "C" Q_DECL_EXPORT
QObjectPrivate::ConnectionList *ritual_ZN14QObjectPrivate12SignalVector2atEi(
    QObjectPrivate::SignalVector *self,
    int i) {
  return &(self->at(i));
}

//  const ConnectionList &QObjectPrivate::SignalVector::at(int i) const
extern "C" Q_DECL_EXPORT
QObjectPrivate::ConnectionList *ritual_ZNK14QObjectPrivate12SignalVector2atEi(
    const QObjectPrivate::SignalVector *self,
    int i) {
  return new QObjectPrivate::ConnectionList(self->at(i));
}

//  int QObjectPrivate::SignalVector::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QObjectPrivate12SignalVector5countEv(
    const QObjectPrivate::SignalVector *self) {
  return self->count();
}

//  QObjectPrivate::SignalVector::~SignalVector()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QObjectPrivate12SignalVectorD1Ev(
    QObjectPrivate::SignalVector *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QObjectPrivate::SignalVector::SignalVector()
extern "C" Q_DECL_EXPORT
QObjectPrivate::SignalVector *ritual_ZN14QObjectPrivate12SignalVectorC1Ev() {
  return new QObjectPrivate::SignalVector();
}

//  QObjectPrivate::SignalVector::SignalVector(const
//      QObjectPrivate::SignalVector &other)
extern "C" Q_DECL_EXPORT
QObjectPrivate::SignalVector *ritual_ZN14QObjectPrivate12SignalVectorC1ERKS0_(
    const QObjectPrivate::SignalVector *other) {
  return new QObjectPrivate::SignalVector(*other);
}

//  reads the data member quintptr QObjectPrivate::SignalVector::allocated
extern "C" Q_DECL_EXPORT
quintptr ritual_get_14QObjectPrivate12SignalVector9allocated(
    QObjectPrivate::SignalVector *self) {
  return self->allocated;
}

//  writes the data member quintptr QObjectPrivate::SignalVector::allocated
extern "C" Q_DECL_EXPORT
void ritual_set_14QObjectPrivate12SignalVector9allocated(
    QObjectPrivate::SignalVector *self,
    quintptr value) {
  self->allocated = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QObjectPrivate::SignalVector, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QObjectPrivate_SignalVector() {
  return new QMetaType(QMetaType::fromType<QObjectPrivate::SignalVector>());
}
