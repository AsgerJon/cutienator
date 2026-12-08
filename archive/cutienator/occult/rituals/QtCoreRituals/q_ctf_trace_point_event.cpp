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

//  QCtfTracePointEvent::QCtfTracePointEvent(const QCtfTracePointProvider
//      &provider, const QString &name, const QString &metadata, int size,
//      bool variableSize)
extern "C" Q_DECL_EXPORT
QCtfTracePointEvent *ritual_ZN19QCtfTracePointEventC1ERK22QCtfTracePointProviderRK7QStringS5_ib(
    const QCtfTracePointProvider *provider,
    const QString *name,
    const QString *metadata,
    int size,
    bool variableSize) {
  return new QCtfTracePointEvent(
      *provider,
      *name,
      *metadata,
      size,
      variableSize);
}

//  QCtfTracePointEvent::~QCtfTracePointEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QCtfTracePointEventD1Ev(QCtfTracePointEvent *self) {
  delete self;
}

#endif  // QT_CONFIG(ctf)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(ctf)

//  QCtfTracePointEvent::QCtfTracePointEvent(const QCtfTracePointEvent
//      &other)
extern "C" Q_DECL_EXPORT
QCtfTracePointEvent *ritual_ZN19QCtfTracePointEventC1ERKS_(
    const QCtfTracePointEvent *other) {
  return new QCtfTracePointEvent(*other);
}

//  reads the data member const QCtfTracePointProvider &
//      QCtfTracePointEvent::provider
extern "C" Q_DECL_EXPORT
QCtfTracePointProvider *ritual_get_19QCtfTracePointEvent8provider(
    QCtfTracePointEvent *self) {
  return new QCtfTracePointProvider(self->provider);
}

//  reads the data member const QString QCtfTracePointEvent::eventName
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QCtfTracePointEvent9eventName(
    QCtfTracePointEvent *self) {
  return new QString(self->eventName);
}

//  reads the data member const QString QCtfTracePointEvent::metadata
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QCtfTracePointEvent8metadata(
    QCtfTracePointEvent *self) {
  return new QString(self->metadata);
}

//  reads the data member const int QCtfTracePointEvent::size
extern "C" Q_DECL_EXPORT
int ritual_get_19QCtfTracePointEvent4size(QCtfTracePointEvent *self) {
  return self->size;
}

//  reads the data member const bool QCtfTracePointEvent::variableSize
extern "C" Q_DECL_EXPORT
bool ritual_get_19QCtfTracePointEvent12variableSize(
    QCtfTracePointEvent *self) {
  return self->variableSize;
}

//  reads the data member QCtfTracePointPrivate * QCtfTracePointEvent::d
extern "C" Q_DECL_EXPORT
QCtfTracePointPrivate *ritual_get_19QCtfTracePointEvent1d(
    QCtfTracePointEvent *self) {
  return self->d;
}

//  writes the data member QCtfTracePointPrivate * QCtfTracePointEvent::d
extern "C" Q_DECL_EXPORT
void ritual_set_19QCtfTracePointEvent1d(
    QCtfTracePointEvent *self,
    QCtfTracePointPrivate *value) {
  self->d = value;
}

#endif  // QT_CONFIG(ctf)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(ctf)

//  the QMetaType of QCtfTracePointEvent, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCtfTracePointEvent() {
  return new QMetaType(QMetaType::fromType<QCtfTracePointEvent>());
}

#endif  // QT_CONFIG(ctf)
