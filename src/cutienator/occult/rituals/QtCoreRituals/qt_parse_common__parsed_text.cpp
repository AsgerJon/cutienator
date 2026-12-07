//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qtparsecommon_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qtparsecommon_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>

//  bool QtParseCommon::ParsedText::operator bool() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QtParseCommon10ParsedTextcvbEv(
    const QtParseCommon::ParsedText *self) {
  return self->operator bool();
}

//  bool QtParseCommon::ParsedText::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QtParseCommon10ParsedText7isEmptyEv(
    const QtParseCommon::ParsedText *self) {
  return self->isEmpty();
}

//  qsizetype QtParseCommon::ParsedText::size() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK13QtParseCommon10ParsedText4sizeEv(
    const QtParseCommon::ParsedText *self) {
  return self->size();
}

//  QStringView QtParseCommon::ParsedText::used(QStringView text) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QtParseCommon10ParsedText4usedE11QStringView(
    const QtParseCommon::ParsedText *self,
    const QString *text) {
  return new QString(self->used(QStringView(*text)).toString());
}

//  QtParseCommon::ParsedText::~ParsedText()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QtParseCommon10ParsedTextD1Ev(
    QtParseCommon::ParsedText *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtParseCommon::ParsedText::ParsedText()
extern "C" Q_DECL_EXPORT
QtParseCommon::ParsedText *ritual_ZN13QtParseCommon10ParsedTextC1Ev() {
  return new QtParseCommon::ParsedText();
}

//  QtParseCommon::ParsedText::ParsedText(const QtParseCommon::ParsedText
//      &other)
extern "C" Q_DECL_EXPORT
QtParseCommon::ParsedText *ritual_ZN13QtParseCommon10ParsedTextC1ERKS0_(
    const QtParseCommon::ParsedText *other) {
  return new QtParseCommon::ParsedText(*other);
}

//  reads the data member qsizetype QtParseCommon::ParsedText::startIndex
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_13QtParseCommon10ParsedText10startIndex(
    QtParseCommon::ParsedText *self) {
  return self->startIndex;
}

//  writes the data member qsizetype QtParseCommon::ParsedText::startIndex
extern "C" Q_DECL_EXPORT
void ritual_set_13QtParseCommon10ParsedText10startIndex(
    QtParseCommon::ParsedText *self,
    qsizetype value) {
  self->startIndex = value;
}

//  reads the data member qsizetype QtParseCommon::ParsedText::endIndex
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_13QtParseCommon10ParsedText8endIndex(
    QtParseCommon::ParsedText *self) {
  return self->endIndex;
}

//  writes the data member qsizetype QtParseCommon::ParsedText::endIndex
extern "C" Q_DECL_EXPORT
void ritual_set_13QtParseCommon10ParsedText8endIndex(
    QtParseCommon::ParsedText *self,
    qsizetype value) {
  self->endIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtParseCommon::ParsedText, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtParseCommon_ParsedText() {
  return new QMetaType(QMetaType::fromType<QtParseCommon::ParsedText>());
}
