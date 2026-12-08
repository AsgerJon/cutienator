//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtexthtmlparser_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_TEXTHTMLPARSER)
#if QT_CONFIG(cssparser)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtexthtmlparser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qcssparser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QTextHtmlParser::ExternalStyleSheet::ExternalStyleSheet()
extern "C" Q_DECL_EXPORT
QTextHtmlParser::ExternalStyleSheet *ritual_ZN15QTextHtmlParser18ExternalStyleSheetC1Ev() {
  return new QTextHtmlParser::ExternalStyleSheet();
}

//  QTextHtmlParser::ExternalStyleSheet::ExternalStyleSheet(const QString
//      &_url, const QCss::StyleSheet &_sheet)
extern "C" Q_DECL_EXPORT
QTextHtmlParser::ExternalStyleSheet *ritual_ZN15QTextHtmlParser18ExternalStyleSheetC1ERK7QStringRKN4QCss10StyleSheetE(
    const QString *_url,
    const QCss::StyleSheet *_sheet) {
  return new QTextHtmlParser::ExternalStyleSheet(*_url, *_sheet);
}

//  reads the data member QString QTextHtmlParser::ExternalStyleSheet::url
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QTextHtmlParser18ExternalStyleSheet3url(
    QTextHtmlParser::ExternalStyleSheet *self) {
  return new QString(self->url);
}

//  writes the data member QString QTextHtmlParser::ExternalStyleSheet::url
extern "C" Q_DECL_EXPORT
void ritual_set_15QTextHtmlParser18ExternalStyleSheet3url(
    QTextHtmlParser::ExternalStyleSheet *self,
    const QString *value) {
  self->url = *value;
}

//  reads the data member QCss::StyleSheet
//      QTextHtmlParser::ExternalStyleSheet::sheet
extern "C" Q_DECL_EXPORT
QCss::StyleSheet *ritual_get_15QTextHtmlParser18ExternalStyleSheet5sheet(
    QTextHtmlParser::ExternalStyleSheet *self) {
  return &self->sheet;
}

//  writes the data member QCss::StyleSheet
//      QTextHtmlParser::ExternalStyleSheet::sheet
extern "C" Q_DECL_EXPORT
void ritual_set_15QTextHtmlParser18ExternalStyleSheet5sheet(
    QTextHtmlParser::ExternalStyleSheet *self,
    const QCss::StyleSheet *value) {
  self->sheet = *value;
}

#endif  // QT_CONFIG(cssparser)
#endif  // !defined(QT_NO_TEXTHTMLPARSER)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_TEXTHTMLPARSER)
#if QT_CONFIG(cssparser)

//  QList<QTextHtmlParser::ExternalStyleSheet>::QList()
extern "C" Q_DECL_EXPORT
QList<QTextHtmlParser::ExternalStyleSheet> *ritual_list_make_QTextHtmlParser__ExternalStyleSheet() {
  return new QList<QTextHtmlParser::ExternalStyleSheet>();
}

//  void QList<QTextHtmlParser::ExternalStyleSheet>::append(const
//      QTextHtmlParser::ExternalStyleSheet &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QTextHtmlParser__ExternalStyleSheet(
    QList<QTextHtmlParser::ExternalStyleSheet> *self,
    const QTextHtmlParser::ExternalStyleSheet *element) {
  self->append(*element);
}

//  qsizetype QList<QTextHtmlParser::ExternalStyleSheet>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QTextHtmlParser__ExternalStyleSheet(
    const QList<QTextHtmlParser::ExternalStyleSheet> *self) {
  return self->size();
}

//  const QTextHtmlParser::ExternalStyleSheet
//      &QList<QTextHtmlParser::ExternalStyleSheet>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QTextHtmlParser::ExternalStyleSheet *ritual_list_at_QTextHtmlParser__ExternalStyleSheet(
    const QList<QTextHtmlParser::ExternalStyleSheet> *self,
    long long index) {
  return new QTextHtmlParser::ExternalStyleSheet(self->at(index));
}

//  QList<QTextHtmlParser::ExternalStyleSheet>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QTextHtmlParser__ExternalStyleSheet(
    QList<QTextHtmlParser::ExternalStyleSheet> *self) {
  delete self;
}

#endif  // QT_CONFIG(cssparser)
#endif  // !defined(QT_NO_TEXTHTMLPARSER)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_TEXTHTMLPARSER)
#if QT_CONFIG(cssparser)

//  QTextHtmlParser::ExternalStyleSheet::~ExternalStyleSheet()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QTextHtmlParser18ExternalStyleSheetD1Ev(
    QTextHtmlParser::ExternalStyleSheet *self) {
  delete self;
}

#endif  // QT_CONFIG(cssparser)
#endif  // !defined(QT_NO_TEXTHTMLPARSER)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_TEXTHTMLPARSER)
#if QT_CONFIG(cssparser)

//  the QMetaType of QTextHtmlParser::ExternalStyleSheet, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextHtmlParser_ExternalStyleSheet() {
  return new QMetaType(QMetaType::fromType<QTextHtmlParser::ExternalStyleSheet>());
}

//  the QMetaType of QList<QTextHtmlParser::ExternalStyleSheet>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QTextHtmlParser__ExternalStyleSheet() {
  return new QMetaType(QMetaType::fromType<QList<QTextHtmlParser::ExternalStyleSheet>>());
}

//  the QMetaSequence of QList<QTextHtmlParser::ExternalStyleSheet>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QTextHtmlParser__ExternalStyleSheet() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QTextHtmlParser::ExternalStyleSheet>>());
}

#endif  // QT_CONFIG(cssparser)
#endif  // !defined(QT_NO_TEXTHTMLPARSER)
