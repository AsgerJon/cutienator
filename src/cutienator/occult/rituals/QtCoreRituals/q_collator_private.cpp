//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qcollator_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qcollator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlocale.h>
#include <QtCore/qcollator.h>

//  QCollatorPrivate::QCollatorPrivate(const QLocale &locale)
extern "C" Q_DECL_EXPORT
QCollatorPrivate *ritual_ZN16QCollatorPrivateC1ERK7QLocale(
    const QLocale *locale) {
  return new QCollatorPrivate(*locale);
}

//  bool QCollatorPrivate::isC() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QCollatorPrivate3isCEv(const QCollatorPrivate *self) {
  return self->isC();
}

//  QCollatorSortKey QCollatorPrivate::sortKeyFromData(CollatorKeyType
//      &&data)
extern "C" Q_DECL_EXPORT
QCollatorSortKey *ritual_ZN16QCollatorPrivate15sortKeyFromDataEO10QByteArray(
    CollatorKeyType *data) {
  return new QCollatorSortKey(
      QCollatorPrivate::sortKeyFromData(
          std::move(*data)));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qatomic.h>

//  reads the data member QAtomicInt QCollatorPrivate::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_16QCollatorPrivate3ref(QCollatorPrivate *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QCollatorPrivate::ref
extern "C" Q_DECL_EXPORT
void ritual_set_16QCollatorPrivate3ref(
    QCollatorPrivate *self,
    const QAtomicInt *value) {
  self->ref = *value;
}

//  reads the data member QLocale QCollatorPrivate::locale
extern "C" Q_DECL_EXPORT
QLocale *ritual_get_16QCollatorPrivate6locale(QCollatorPrivate *self) {
  return &self->locale;
}

//  writes the data member QLocale QCollatorPrivate::locale
extern "C" Q_DECL_EXPORT
void ritual_set_16QCollatorPrivate6locale(
    QCollatorPrivate *self,
    const QLocale *value) {
  self->locale = *value;
}

//  reads the data member Qt::CaseSensitivity
//      QCollatorPrivate::caseSensitivity
extern "C" Q_DECL_EXPORT
Qt::CaseSensitivity ritual_get_16QCollatorPrivate15caseSensitivity(
    QCollatorPrivate *self) {
  return self->caseSensitivity;
}

//  writes the data member Qt::CaseSensitivity
//      QCollatorPrivate::caseSensitivity
extern "C" Q_DECL_EXPORT
void ritual_set_16QCollatorPrivate15caseSensitivity(
    QCollatorPrivate *self,
    Qt::CaseSensitivity value) {
  self->caseSensitivity = value;
}

//  reads the data member bool QCollatorPrivate::numericMode
extern "C" Q_DECL_EXPORT
bool ritual_get_16QCollatorPrivate11numericMode(QCollatorPrivate *self) {
  return self->numericMode;
}

//  writes the data member bool QCollatorPrivate::numericMode
extern "C" Q_DECL_EXPORT
void ritual_set_16QCollatorPrivate11numericMode(
    QCollatorPrivate *self,
    bool value) {
  self->numericMode = value;
}

//  reads the data member bool QCollatorPrivate::ignorePunctuation
extern "C" Q_DECL_EXPORT
bool ritual_get_16QCollatorPrivate17ignorePunctuation(
    QCollatorPrivate *self) {
  return self->ignorePunctuation;
}

//  writes the data member bool QCollatorPrivate::ignorePunctuation
extern "C" Q_DECL_EXPORT
void ritual_set_16QCollatorPrivate17ignorePunctuation(
    QCollatorPrivate *self,
    bool value) {
  self->ignorePunctuation = value;
}

//  reads the data member bool QCollatorPrivate::dirty
extern "C" Q_DECL_EXPORT
bool ritual_get_16QCollatorPrivate5dirty(QCollatorPrivate *self) {
  return self->dirty;
}

//  writes the data member bool QCollatorPrivate::dirty
extern "C" Q_DECL_EXPORT
void ritual_set_16QCollatorPrivate5dirty(
    QCollatorPrivate *self,
    bool value) {
  self->dirty = value;
}

//  reads the data member CollatorType QCollatorPrivate::collator
extern "C" Q_DECL_EXPORT
CollatorType ritual_get_16QCollatorPrivate8collator(QCollatorPrivate *self) {
  return self->collator;
}

//  writes the data member CollatorType QCollatorPrivate::collator
extern "C" Q_DECL_EXPORT
void ritual_set_16QCollatorPrivate8collator(
    QCollatorPrivate *self,
    CollatorType value) {
  self->collator = value;
}
