//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qtextstream_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qtextstream_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextStreamPrivate::PaddingResult, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextStreamPrivate_PaddingResult() {
  return new QMetaType(QMetaType::fromType<QTextStreamPrivate::PaddingResult>());
}
