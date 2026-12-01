//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextmarkdownwriter_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(textmarkdownwriter)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qtextmarkdownwriter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QTextMarkdownWriter::ListInfo::ListInfo()
extern "C" Q_DECL_EXPORT
QTextMarkdownWriter::ListInfo *ritual_ZN19QTextMarkdownWriter8ListInfoC1Ev() {
  return new QTextMarkdownWriter::ListInfo();
}

//  reads the data member bool QTextMarkdownWriter::ListInfo::loose
extern "C" Q_DECL_EXPORT
bool ritual_get_19QTextMarkdownWriter8ListInfo5loose(
    QTextMarkdownWriter::ListInfo *self) {
  return self->loose;
}

//  writes the data member bool QTextMarkdownWriter::ListInfo::loose
extern "C" Q_DECL_EXPORT
void ritual_set_19QTextMarkdownWriter8ListInfo5loose(
    QTextMarkdownWriter::ListInfo *self,
    bool value) {
  self->loose = value;
}

#endif  // QT_CONFIG(textmarkdownwriter)
