//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qtextstream_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qtextstream_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QTextStreamPrivate::PaddingResult::~PaddingResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QTextStreamPrivate13PaddingResultD1Ev(
    QTextStreamPrivate::PaddingResult *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTextStreamPrivate::PaddingResult::PaddingResult()
extern "C" Q_DECL_EXPORT
QTextStreamPrivate::PaddingResult *ritual_ZN18QTextStreamPrivate13PaddingResultC1Ev() {
  return new QTextStreamPrivate::PaddingResult();
}

//  QTextStreamPrivate::PaddingResult::PaddingResult(const
//      QTextStreamPrivate::PaddingResult &other)
extern "C" Q_DECL_EXPORT
QTextStreamPrivate::PaddingResult *ritual_ZN18QTextStreamPrivate13PaddingResultC1ERKS0_(
    const QTextStreamPrivate::PaddingResult *other) {
  return new QTextStreamPrivate::PaddingResult(*other);
}

//  reads the data member qsizetype QTextStreamPrivate::PaddingResult::left
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_18QTextStreamPrivate13PaddingResult4left(
    QTextStreamPrivate::PaddingResult *self) {
  return self->left;
}

//  writes the data member qsizetype QTextStreamPrivate::PaddingResult::left
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextStreamPrivate13PaddingResult4left(
    QTextStreamPrivate::PaddingResult *self,
    qsizetype value) {
  self->left = value;
}

//  reads the data member qsizetype QTextStreamPrivate::PaddingResult::right
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_18QTextStreamPrivate13PaddingResult5right(
    QTextStreamPrivate::PaddingResult *self) {
  return self->right;
}

//  writes the data member qsizetype QTextStreamPrivate::PaddingResult::right
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextStreamPrivate13PaddingResult5right(
    QTextStreamPrivate::PaddingResult *self,
    qsizetype value) {
  self->right = value;
}
