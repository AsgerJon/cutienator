//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qobjectdefs.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qobjectdefs.h>
#include <QtCore/qmetatype.h>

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

//  QMetaMethodArgument::~QMetaMethodArgument()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QMetaMethodArgumentD1Ev(QMetaMethodArgument *self) {
  delete self;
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

//  the QMetaType of QMetaMethodArgument, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMetaMethodArgument() {
  return new QMetaType(QMetaType::fromType<QMetaMethodArgument>());
}
