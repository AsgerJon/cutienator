//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qmimeprovider_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qmimeprovider_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QMimeMagicResult::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QMimeMagicResult7isValidEv(const QMimeMagicResult *self) {
  return self->isValid();
}

//  QMimeMagicResult::~QMimeMagicResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QMimeMagicResultD1Ev(QMimeMagicResult *self) {
  delete self;
}

#endif  // QT_CONFIG(mimetype)
#endif  // QT_CONFIG(mimetype)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
#include <QtCore/qstring.h>

//  QMimeMagicResult::QMimeMagicResult()
extern "C" Q_DECL_EXPORT
QMimeMagicResult *ritual_ZN16QMimeMagicResultC1Ev() {
  return new QMimeMagicResult();
}

//  QMimeMagicResult::QMimeMagicResult(const QMimeMagicResult &other)
extern "C" Q_DECL_EXPORT
QMimeMagicResult *ritual_ZN16QMimeMagicResultC1ERKS_(
    const QMimeMagicResult *other) {
  return new QMimeMagicResult(*other);
}

//  reads the data member QString QMimeMagicResult::candidate
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QMimeMagicResult9candidate(QMimeMagicResult *self) {
  return new QString(self->candidate);
}

//  writes the data member QString QMimeMagicResult::candidate
extern "C" Q_DECL_EXPORT
void ritual_set_16QMimeMagicResult9candidate(
    QMimeMagicResult *self,
    const QString *value) {
  self->candidate = *value;
}

//  reads the data member int QMimeMagicResult::accuracy
extern "C" Q_DECL_EXPORT
int ritual_get_16QMimeMagicResult8accuracy(QMimeMagicResult *self) {
  return self->accuracy;
}

//  writes the data member int QMimeMagicResult::accuracy
extern "C" Q_DECL_EXPORT
void ritual_set_16QMimeMagicResult8accuracy(
    QMimeMagicResult *self,
    int value) {
  self->accuracy = value;
}

#endif  // QT_CONFIG(mimetype)
#endif  // QT_CONFIG(mimetype)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)

//  the QMetaType of QMimeMagicResult, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMimeMagicResult() {
  return new QMetaType(QMetaType::fromType<QMimeMagicResult>());
}

#endif  // QT_CONFIG(mimetype)
#endif  // QT_CONFIG(mimetype)
