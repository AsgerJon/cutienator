//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qobjectdefs.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qobjectdefs.h>

//  QMethodRawArguments::~QMethodRawArguments()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QMethodRawArgumentsD1Ev(QMethodRawArguments *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMethodRawArguments, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMethodRawArguments() {
  return new QMetaType(QMetaType::fromType<QMethodRawArguments>());
}
