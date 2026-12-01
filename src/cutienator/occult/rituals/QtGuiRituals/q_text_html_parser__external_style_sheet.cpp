//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtexthtmlparser_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_TEXTHTMLPARSER)
#if QT_CONFIG(cssparser)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qtexthtmlparser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qcssparser_p.h>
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
