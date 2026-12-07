//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qdatastream.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if !defined(QT_NO_DATASTREAM)
#include <QtCore/qdatastream.h>

//  QtPrivate::StreamStateSaver::StreamStateSaver(QDataStream *s)
extern "C" Q_DECL_EXPORT
QtPrivate::StreamStateSaver *ritual_ZN9QtPrivate16StreamStateSaverC1EP11QDataStream(
    QDataStream *s) {
  return new QtPrivate::StreamStateSaver(s);
}

//  QtPrivate::StreamStateSaver::~StreamStateSaver()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate16StreamStateSaverD1Ev(
    QtPrivate::StreamStateSaver *self) {
  delete self;
}

#endif  // !defined(QT_NO_DATASTREAM)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DATASTREAM)

//  reads the data member QDataStream * QtPrivate::StreamStateSaver::stream
extern "C" Q_DECL_EXPORT
QDataStream *ritual_get_9QtPrivate16StreamStateSaver6stream(
    QtPrivate::StreamStateSaver *self) {
  return self->stream;
}

//  writes the data member QDataStream * QtPrivate::StreamStateSaver::stream
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate16StreamStateSaver6stream(
    QtPrivate::StreamStateSaver *self,
    QDataStream *value) {
  self->stream = value;
}

//  reads the data member QDataStream::Status
//      QtPrivate::StreamStateSaver::oldStatus
extern "C" Q_DECL_EXPORT
QDataStream::Status ritual_get_9QtPrivate16StreamStateSaver9oldStatus(
    QtPrivate::StreamStateSaver *self) {
  return self->oldStatus;
}

//  writes the data member QDataStream::Status
//      QtPrivate::StreamStateSaver::oldStatus
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate16StreamStateSaver9oldStatus(
    QtPrivate::StreamStateSaver *self,
    QDataStream::Status value) {
  self->oldStatus = value;
}

#endif  // !defined(QT_NO_DATASTREAM)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DATASTREAM)

//  the QMetaType of QtPrivate::StreamStateSaver, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_StreamStateSaver() {
  return new QMetaType(QMetaType::fromType<QtPrivate::StreamStateSaver>());
}

#endif  // !defined(QT_NO_DATASTREAM)
