//  Written by dev_tooling.RitualGenerator from the records of
//  QtTextToSpeech/6.12.0/QtTextToSpeech/private/qvoice_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtTextToSpeech/QtTextToSpeech>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtTextToSpeech/private/qvoice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlocale.h>
#include <QtCore/qvariant.h>

//  QVoicePrivate::QVoicePrivate()
extern "C" Q_DECL_EXPORT
QVoicePrivate *ritual_ZN13QVoicePrivateC1Ev() {
  return new QVoicePrivate();
}

//  QVoicePrivate::QVoicePrivate(const QString &n, const QLocale &l,
//      QVoice::Gender g, QVoice::Age a, const QVariant &d)
extern "C" Q_DECL_EXPORT
QVoicePrivate *ritual_ZN13QVoicePrivateC1ERK7QStringRK7QLocaleN6QVoice6GenderENS6_3AgeERK8QVariant(
    const QString *n,
    const QLocale *l,
    QVoice::Gender g,
    QVoice::Age a,
    const QVariant *d) {
  return new QVoicePrivate(*n, *l, g, a, *d);
}

//  QVoicePrivate::~QVoicePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QVoicePrivateD1Ev(QVoicePrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QVoicePrivate::QVoicePrivate(const QVoicePrivate &other)
extern "C" Q_DECL_EXPORT
QVoicePrivate *ritual_ZN13QVoicePrivateC1ERKS_(const QVoicePrivate *other) {
  return new QVoicePrivate(*other);
}

//  reads the data member QString QVoicePrivate::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QVoicePrivate4name(QVoicePrivate *self) {
  return new QString(self->name);
}

//  writes the data member QString QVoicePrivate::name
extern "C" Q_DECL_EXPORT
void ritual_set_13QVoicePrivate4name(
    QVoicePrivate *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QLocale QVoicePrivate::locale
extern "C" Q_DECL_EXPORT
QLocale *ritual_get_13QVoicePrivate6locale(QVoicePrivate *self) {
  return &self->locale;
}

//  writes the data member QLocale QVoicePrivate::locale
extern "C" Q_DECL_EXPORT
void ritual_set_13QVoicePrivate6locale(
    QVoicePrivate *self,
    const QLocale *value) {
  self->locale = *value;
}

//  reads the data member QVoice::Gender QVoicePrivate::gender
extern "C" Q_DECL_EXPORT
QVoice::Gender ritual_get_13QVoicePrivate6gender(QVoicePrivate *self) {
  return self->gender;
}

//  writes the data member QVoice::Gender QVoicePrivate::gender
extern "C" Q_DECL_EXPORT
void ritual_set_13QVoicePrivate6gender(
    QVoicePrivate *self,
    QVoice::Gender value) {
  self->gender = value;
}

//  reads the data member QVoice::Age QVoicePrivate::age
extern "C" Q_DECL_EXPORT
QVoice::Age ritual_get_13QVoicePrivate3age(QVoicePrivate *self) {
  return self->age;
}

//  writes the data member QVoice::Age QVoicePrivate::age
extern "C" Q_DECL_EXPORT
void ritual_set_13QVoicePrivate3age(QVoicePrivate *self, QVoice::Age value) {
  self->age = value;
}

//  reads the data member QVariant QVoicePrivate::data
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_13QVoicePrivate4data(QVoicePrivate *self) {
  return &self->data;
}

//  writes the data member QVariant QVoicePrivate::data
extern "C" Q_DECL_EXPORT
void ritual_set_13QVoicePrivate4data(
    QVoicePrivate *self,
    const QVariant *value) {
  self->data = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QVoicePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVoicePrivate() {
  return new QMetaType(QMetaType::fromType<QVoicePrivate>());
}
