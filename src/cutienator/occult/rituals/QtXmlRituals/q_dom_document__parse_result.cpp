//  Written by dev_tooling.RitualGenerator from the records of QtXml/qdom.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtXml/qtxmlglobal.h>
#if QT_CONFIG(dom)
#if QT_CONFIG(dom)
#include <QtXml/qdom.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetatype.h>

//  bool QDomDocument::ParseResult::operator bool() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QDomDocument11ParseResultcvbEv(
    const QDomDocument::ParseResult *self) {
  return self->operator bool();
}

//  QDomDocument::ParseResult::ParseResult()
extern "C" Q_DECL_EXPORT
QDomDocument::ParseResult *ritual_ZN12QDomDocument11ParseResultC1Ev() {
  return new QDomDocument::ParseResult();
}

//  QDomDocument::ParseResult::ParseResult(const QDomDocument::ParseResult
//      &other)
extern "C" Q_DECL_EXPORT
QDomDocument::ParseResult *ritual_ZN12QDomDocument11ParseResultC1ERKS0_(
    const QDomDocument::ParseResult *other) {
  return new QDomDocument::ParseResult(*other);
}

//  QDomDocument::ParseResult::~ParseResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QDomDocument11ParseResultD1Ev(
    QDomDocument::ParseResult *self) {
  delete self;
}

//  reads the data member QString QDomDocument::ParseResult::errorMessage
extern "C" Q_DECL_EXPORT
QString *ritual_get_12QDomDocument11ParseResult12errorMessage(
    QDomDocument::ParseResult *self) {
  return new QString(self->errorMessage);
}

//  writes the data member QString QDomDocument::ParseResult::errorMessage
extern "C" Q_DECL_EXPORT
void ritual_set_12QDomDocument11ParseResult12errorMessage(
    QDomDocument::ParseResult *self,
    const QString *value) {
  self->errorMessage = *value;
}

//  reads the data member qsizetype QDomDocument::ParseResult::errorLine
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_12QDomDocument11ParseResult9errorLine(
    QDomDocument::ParseResult *self) {
  return self->errorLine;
}

//  writes the data member qsizetype QDomDocument::ParseResult::errorLine
extern "C" Q_DECL_EXPORT
void ritual_set_12QDomDocument11ParseResult9errorLine(
    QDomDocument::ParseResult *self,
    qsizetype value) {
  self->errorLine = value;
}

//  reads the data member qsizetype QDomDocument::ParseResult::errorColumn
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_12QDomDocument11ParseResult11errorColumn(
    QDomDocument::ParseResult *self) {
  return self->errorColumn;
}

//  writes the data member qsizetype QDomDocument::ParseResult::errorColumn
extern "C" Q_DECL_EXPORT
void ritual_set_12QDomDocument11ParseResult11errorColumn(
    QDomDocument::ParseResult *self,
    qsizetype value) {
  self->errorColumn = value;
}

//  the QMetaType of QDomDocument::ParseResult, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDomDocument_ParseResult() {
  return new QMetaType(QMetaType::fromType<QDomDocument::ParseResult>());
}

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)
