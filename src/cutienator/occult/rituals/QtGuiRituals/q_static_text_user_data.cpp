//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qstatictext_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qstatictext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QStaticTextUserData::QStaticTextUserData(Type t)
extern "C" Q_DECL_EXPORT
QStaticTextUserData *ritual_ZN19QStaticTextUserDataC1ENS_4TypeE(
    QStaticTextUserData::Type t) {
  return new QStaticTextUserData(t);
}

//  QStaticTextUserData::~QStaticTextUserData()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QStaticTextUserDataD1Ev(QStaticTextUserData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qatomic.h>

//  QStaticTextUserData::QStaticTextUserData(const QStaticTextUserData
//      &other)
extern "C" Q_DECL_EXPORT
QStaticTextUserData *ritual_ZN19QStaticTextUserDataC1ERKS_(
    const QStaticTextUserData *other) {
  return new QStaticTextUserData(*other);
}

//  reads the data member QAtomicInt QStaticTextUserData::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_19QStaticTextUserData3ref(QStaticTextUserData *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QStaticTextUserData::ref
extern "C" Q_DECL_EXPORT
void ritual_set_19QStaticTextUserData3ref(
    QStaticTextUserData *self,
    const QAtomicInt *value) {
  self->ref = *value;
}

//  reads the data member Type QStaticTextUserData::type
extern "C" Q_DECL_EXPORT
QStaticTextUserData::Type ritual_get_19QStaticTextUserData4type(
    QStaticTextUserData *self) {
  return self->type;
}

//  writes the data member Type QStaticTextUserData::type
extern "C" Q_DECL_EXPORT
void ritual_set_19QStaticTextUserData4type(
    QStaticTextUserData *self,
    QStaticTextUserData::Type value) {
  self->type = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStaticTextUserData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStaticTextUserData() {
  return new QMetaType(QMetaType::fromType<QStaticTextUserData>());
}
