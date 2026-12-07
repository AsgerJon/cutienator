//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qobjectdefs.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qobjectdefs.h>

//  QMetaMethodArgument::~QMetaMethodArgument()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QMetaMethodArgumentD1Ev(QMetaMethodArgument *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QMetaMethodArgument::QMetaMethodArgument()
extern "C" Q_DECL_EXPORT
QMetaMethodArgument *ritual_ZN19QMetaMethodArgumentC1Ev() {
  return new QMetaMethodArgument();
}

//  QMetaMethodArgument::QMetaMethodArgument(const QMetaMethodArgument
//      &other)
extern "C" Q_DECL_EXPORT
QMetaMethodArgument *ritual_ZN19QMetaMethodArgumentC1ERKS_(
    const QMetaMethodArgument *other) {
  return new QMetaMethodArgument(*other);
}

//  reads the data member const QtPrivate::QMetaTypeInterface *
//      QMetaMethodArgument::metaType
extern "C" Q_DECL_EXPORT
const QtPrivate::QMetaTypeInterface *ritual_get_19QMetaMethodArgument8metaType(
    QMetaMethodArgument *self) {
  return self->metaType;
}

//  writes the data member const QtPrivate::QMetaTypeInterface *
//      QMetaMethodArgument::metaType
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetaMethodArgument8metaType(
    QMetaMethodArgument *self,
    const QtPrivate::QMetaTypeInterface *value) {
  self->metaType = value;
}

//  reads the data member const char * QMetaMethodArgument::name
extern "C" Q_DECL_EXPORT
const char *ritual_get_19QMetaMethodArgument4name(
    QMetaMethodArgument *self) {
  return self->name;
}

//  writes the data member const char * QMetaMethodArgument::name
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetaMethodArgument4name(
    QMetaMethodArgument *self,
    const char *value) {
  self->name = value;
}

//  reads the data member const void * QMetaMethodArgument::data
extern "C" Q_DECL_EXPORT
const void *ritual_get_19QMetaMethodArgument4data(
    QMetaMethodArgument *self) {
  return self->data;
}

//  writes the data member const void * QMetaMethodArgument::data
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetaMethodArgument4data(
    QMetaMethodArgument *self,
    const void *value) {
  self->data = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMetaMethodArgument, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMetaMethodArgument() {
  return new QMetaType(QMetaType::fromType<QMetaMethodArgument>());
}
