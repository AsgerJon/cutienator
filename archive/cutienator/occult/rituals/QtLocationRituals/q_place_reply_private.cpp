//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qplacereply_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qplacereply_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPlaceReplyPrivate::~QPlaceReplyPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QPlaceReplyPrivateD1Ev(QPlaceReplyPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QPlaceReplyPrivate::QPlaceReplyPrivate()
extern "C" Q_DECL_EXPORT
QPlaceReplyPrivate *ritual_ZN18QPlaceReplyPrivateC1Ev() {
  return new QPlaceReplyPrivate();
}

//  QPlaceReplyPrivate::QPlaceReplyPrivate(const QPlaceReplyPrivate &other)
extern "C" Q_DECL_EXPORT
QPlaceReplyPrivate *ritual_ZN18QPlaceReplyPrivateC1ERKS_(
    const QPlaceReplyPrivate *other) {
  return new QPlaceReplyPrivate(*other);
}

//  reads the data member bool QPlaceReplyPrivate::isFinished
extern "C" Q_DECL_EXPORT
bool ritual_get_18QPlaceReplyPrivate10isFinished(QPlaceReplyPrivate *self) {
  return self->isFinished;
}

//  writes the data member bool QPlaceReplyPrivate::isFinished
extern "C" Q_DECL_EXPORT
void ritual_set_18QPlaceReplyPrivate10isFinished(
    QPlaceReplyPrivate *self,
    bool value) {
  self->isFinished = value;
}

//  reads the data member QPlaceReply::Error QPlaceReplyPrivate::error
extern "C" Q_DECL_EXPORT
QPlaceReply::Error ritual_get_18QPlaceReplyPrivate5error(
    QPlaceReplyPrivate *self) {
  return self->error;
}

//  writes the data member QPlaceReply::Error QPlaceReplyPrivate::error
extern "C" Q_DECL_EXPORT
void ritual_set_18QPlaceReplyPrivate5error(
    QPlaceReplyPrivate *self,
    QPlaceReply::Error value) {
  self->error = value;
}

//  reads the data member QString QPlaceReplyPrivate::errorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QPlaceReplyPrivate11errorString(
    QPlaceReplyPrivate *self) {
  return new QString(self->errorString);
}

//  writes the data member QString QPlaceReplyPrivate::errorString
extern "C" Q_DECL_EXPORT
void ritual_set_18QPlaceReplyPrivate11errorString(
    QPlaceReplyPrivate *self,
    const QString *value) {
  self->errorString = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlaceReplyPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlaceReplyPrivate() {
  return new QMetaType(QMetaType::fromType<QPlaceReplyPrivate>());
}
