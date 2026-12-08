//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextmarkdownwriter_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(textmarkdownwriter)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextmarkdownwriter_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(textmarkdownwriter)

//  QTextMarkdownWriter::ListInfo::~ListInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QTextMarkdownWriter8ListInfoD1Ev(
    QTextMarkdownWriter::ListInfo *self) {
  delete self;
}

#endif  // QT_CONFIG(textmarkdownwriter)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(textmarkdownwriter)

//  the QMetaType of QTextMarkdownWriter::ListInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextMarkdownWriter_ListInfo() {
  return new QMetaType(QMetaType::fromType<QTextMarkdownWriter::ListInfo>());
}

#endif  // QT_CONFIG(textmarkdownwriter)
