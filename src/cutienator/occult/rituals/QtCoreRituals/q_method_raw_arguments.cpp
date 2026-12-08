//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qobjectdefs.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qobjectdefs.h>
#include <QtCore/qmetatype.h>

//  QMethodRawArguments::QMethodRawArguments()
extern "C" Q_DECL_EXPORT
QMethodRawArguments *ritual_ZN19QMethodRawArgumentsC1Ev() {
  return new QMethodRawArguments();
}

//  QMethodRawArguments::QMethodRawArguments(const QMethodRawArguments
//      &other)
extern "C" Q_DECL_EXPORT
QMethodRawArguments *ritual_ZN19QMethodRawArgumentsC1ERKS_(
    const QMethodRawArguments *other) {
  return new QMethodRawArguments(*other);
}

//  QMethodRawArguments::~QMethodRawArguments()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QMethodRawArgumentsD1Ev(QMethodRawArguments *self) {
  delete self;
}

//  reads the data member void ** QMethodRawArguments::arguments
extern "C" Q_DECL_EXPORT
void **ritual_get_19QMethodRawArguments9arguments(
    QMethodRawArguments *self) {
  return self->arguments;
}

//  writes the data member void ** QMethodRawArguments::arguments
extern "C" Q_DECL_EXPORT
void ritual_set_19QMethodRawArguments9arguments(
    QMethodRawArguments *self,
    void **value) {
  self->arguments = value;
}

//  the QMetaType of QMethodRawArguments, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMethodRawArguments() {
  return new QMetaType(QMetaType::fromType<QMethodRawArguments>());
}
