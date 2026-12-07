//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qctf_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(ctf)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qctf_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QCtfTraceMetadata::QCtfTraceMetadata(QCtfTracePointProvider &provider,
//      const QString &name, const QString &metadata)
extern "C" Q_DECL_EXPORT
QCtfTraceMetadata *ritual_ZN17QCtfTraceMetadataC1ER22QCtfTracePointProviderRK7QStringS4_(
    QCtfTracePointProvider *provider,
    const QString *name,
    const QString *metadata) {
  return new QCtfTraceMetadata(*provider, *name, *metadata);
}

//  QCtfTraceMetadata::~QCtfTraceMetadata()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QCtfTraceMetadataD1Ev(QCtfTraceMetadata *self) {
  delete self;
}

#endif  // QT_CONFIG(ctf)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(ctf)

//  QCtfTraceMetadata::QCtfTraceMetadata(const QCtfTraceMetadata &other)
extern "C" Q_DECL_EXPORT
QCtfTraceMetadata *ritual_ZN17QCtfTraceMetadataC1ERKS_(
    const QCtfTraceMetadata *other) {
  return new QCtfTraceMetadata(*other);
}

//  reads the data member const QString QCtfTraceMetadata::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QCtfTraceMetadata4name(QCtfTraceMetadata *self) {
  return new QString(self->name);
}

//  reads the data member const QString QCtfTraceMetadata::metadata
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QCtfTraceMetadata8metadata(QCtfTraceMetadata *self) {
  return new QString(self->metadata);
}

//  reads the data member QCtfTraceMetadata * QCtfTraceMetadata::next
extern "C" Q_DECL_EXPORT
QCtfTraceMetadata *ritual_get_17QCtfTraceMetadata4next(
    QCtfTraceMetadata *self) {
  return self->next;
}

//  writes the data member QCtfTraceMetadata * QCtfTraceMetadata::next
extern "C" Q_DECL_EXPORT
void ritual_set_17QCtfTraceMetadata4next(
    QCtfTraceMetadata *self,
    QCtfTraceMetadata *value) {
  self->next = value;
}

#endif  // QT_CONFIG(ctf)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(ctf)

//  the QMetaType of QCtfTraceMetadata, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCtfTraceMetadata() {
  return new QMetaType(QMetaType::fromType<QCtfTraceMetadata>());
}

#endif  // QT_CONFIG(ctf)
