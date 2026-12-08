//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qobject_p_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qobject_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QObjectPrivate::ConnectionOrSignalVector::~ConnectionOrSignalVector()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QObjectPrivate24ConnectionOrSignalVectorD1Ev(
    QObjectPrivate::ConnectionOrSignalVector *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QObjectPrivate::ConnectionOrSignalVector::ConnectionOrSignalVector()
extern "C" Q_DECL_EXPORT
QObjectPrivate::ConnectionOrSignalVector *ritual_ZN14QObjectPrivate24ConnectionOrSignalVectorC1Ev() {
  return new QObjectPrivate::ConnectionOrSignalVector();
}

//  QObjectPrivate::ConnectionOrSignalVector::ConnectionOrSignalVector(const
//      QObjectPrivate::ConnectionOrSignalVector &other)
extern "C" Q_DECL_EXPORT
QObjectPrivate::ConnectionOrSignalVector *ritual_ZN14QObjectPrivate24ConnectionOrSignalVectorC1ERKS0_(
    const QObjectPrivate::ConnectionOrSignalVector *other) {
  return new QObjectPrivate::ConnectionOrSignalVector(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QObjectPrivate::ConnectionOrSignalVector, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QObjectPrivate_ConnectionOrSignalVector() {
  return new QMetaType(QMetaType::fromType<QObjectPrivate::ConnectionOrSignalVector>());
}
