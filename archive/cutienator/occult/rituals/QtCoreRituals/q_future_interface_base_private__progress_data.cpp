//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qfutureinterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(future)
#if QT_CONFIG(future)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qfutureinterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QFutureInterfaceBasePrivate::ProgressData::~ProgressData()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QFutureInterfaceBasePrivate12ProgressDataD1Ev(
    QFutureInterfaceBasePrivate::ProgressData *self) {
  delete self;
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(future)
#if QT_CONFIG(future)
#include <QtCore/qstring.h>

//  QFutureInterfaceBasePrivate::ProgressData::ProgressData()
extern "C" Q_DECL_EXPORT
QFutureInterfaceBasePrivate::ProgressData *ritual_ZN27QFutureInterfaceBasePrivate12ProgressDataC1Ev() {
  return new QFutureInterfaceBasePrivate::ProgressData();
}

//  QFutureInterfaceBasePrivate::ProgressData::ProgressData(const
//      QFutureInterfaceBasePrivate::ProgressData &other)
extern "C" Q_DECL_EXPORT
QFutureInterfaceBasePrivate::ProgressData *ritual_ZN27QFutureInterfaceBasePrivate12ProgressDataC1ERKS0_(
    const QFutureInterfaceBasePrivate::ProgressData *other) {
  return new QFutureInterfaceBasePrivate::ProgressData(*other);
}

//  reads the data member int
//      QFutureInterfaceBasePrivate::ProgressData::minimum
extern "C" Q_DECL_EXPORT
int ritual_get_27QFutureInterfaceBasePrivate12ProgressData7minimum(
    QFutureInterfaceBasePrivate::ProgressData *self) {
  return self->minimum;
}

//  writes the data member int
//      QFutureInterfaceBasePrivate::ProgressData::minimum
extern "C" Q_DECL_EXPORT
void ritual_set_27QFutureInterfaceBasePrivate12ProgressData7minimum(
    QFutureInterfaceBasePrivate::ProgressData *self,
    int value) {
  self->minimum = value;
}

//  reads the data member int
//      QFutureInterfaceBasePrivate::ProgressData::maximum
extern "C" Q_DECL_EXPORT
int ritual_get_27QFutureInterfaceBasePrivate12ProgressData7maximum(
    QFutureInterfaceBasePrivate::ProgressData *self) {
  return self->maximum;
}

//  writes the data member int
//      QFutureInterfaceBasePrivate::ProgressData::maximum
extern "C" Q_DECL_EXPORT
void ritual_set_27QFutureInterfaceBasePrivate12ProgressData7maximum(
    QFutureInterfaceBasePrivate::ProgressData *self,
    int value) {
  self->maximum = value;
}

//  reads the data member QString
//      QFutureInterfaceBasePrivate::ProgressData::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_27QFutureInterfaceBasePrivate12ProgressData4text(
    QFutureInterfaceBasePrivate::ProgressData *self) {
  return new QString(self->text);
}

//  writes the data member QString
//      QFutureInterfaceBasePrivate::ProgressData::text
extern "C" Q_DECL_EXPORT
void ritual_set_27QFutureInterfaceBasePrivate12ProgressData4text(
    QFutureInterfaceBasePrivate::ProgressData *self,
    const QString *value) {
  self->text = *value;
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(future)
#if QT_CONFIG(future)

//  the QMetaType of QFutureInterfaceBasePrivate::ProgressData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFutureInterfaceBasePrivate_ProgressData() {
  return new QMetaType(QMetaType::fromType<QFutureInterfaceBasePrivate::ProgressData>());
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)
