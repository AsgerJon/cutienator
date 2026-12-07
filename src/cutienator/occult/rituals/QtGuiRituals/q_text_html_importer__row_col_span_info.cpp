//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextdocumentfragment_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_TEXTHTMLPARSER)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextdocumentfragment_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QTextHtmlImporter::RowColSpanInfo::RowColSpanInfo()
extern "C" Q_DECL_EXPORT
QTextHtmlImporter::RowColSpanInfo *ritual_ZN17QTextHtmlImporter14RowColSpanInfoC1Ev() {
  return new QTextHtmlImporter::RowColSpanInfo();
}

//  reads the data member int QTextHtmlImporter::RowColSpanInfo::row
extern "C" Q_DECL_EXPORT
int ritual_get_17QTextHtmlImporter14RowColSpanInfo3row(
    QTextHtmlImporter::RowColSpanInfo *self) {
  return self->row;
}

//  writes the data member int QTextHtmlImporter::RowColSpanInfo::row
extern "C" Q_DECL_EXPORT
void ritual_set_17QTextHtmlImporter14RowColSpanInfo3row(
    QTextHtmlImporter::RowColSpanInfo *self,
    int value) {
  self->row = value;
}

//  reads the data member int QTextHtmlImporter::RowColSpanInfo::col
extern "C" Q_DECL_EXPORT
int ritual_get_17QTextHtmlImporter14RowColSpanInfo3col(
    QTextHtmlImporter::RowColSpanInfo *self) {
  return self->col;
}

//  writes the data member int QTextHtmlImporter::RowColSpanInfo::col
extern "C" Q_DECL_EXPORT
void ritual_set_17QTextHtmlImporter14RowColSpanInfo3col(
    QTextHtmlImporter::RowColSpanInfo *self,
    int value) {
  self->col = value;
}

//  reads the data member int QTextHtmlImporter::RowColSpanInfo::rowSpan
extern "C" Q_DECL_EXPORT
int ritual_get_17QTextHtmlImporter14RowColSpanInfo7rowSpan(
    QTextHtmlImporter::RowColSpanInfo *self) {
  return self->rowSpan;
}

//  writes the data member int QTextHtmlImporter::RowColSpanInfo::rowSpan
extern "C" Q_DECL_EXPORT
void ritual_set_17QTextHtmlImporter14RowColSpanInfo7rowSpan(
    QTextHtmlImporter::RowColSpanInfo *self,
    int value) {
  self->rowSpan = value;
}

//  reads the data member int QTextHtmlImporter::RowColSpanInfo::colSpan
extern "C" Q_DECL_EXPORT
int ritual_get_17QTextHtmlImporter14RowColSpanInfo7colSpan(
    QTextHtmlImporter::RowColSpanInfo *self) {
  return self->colSpan;
}

//  writes the data member int QTextHtmlImporter::RowColSpanInfo::colSpan
extern "C" Q_DECL_EXPORT
void ritual_set_17QTextHtmlImporter14RowColSpanInfo7colSpan(
    QTextHtmlImporter::RowColSpanInfo *self,
    int value) {
  self->colSpan = value;
}

#endif  // !defined(QT_NO_TEXTHTMLPARSER)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_TEXTHTMLPARSER)

//  QTextHtmlImporter::RowColSpanInfo::~RowColSpanInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QTextHtmlImporter14RowColSpanInfoD1Ev(
    QTextHtmlImporter::RowColSpanInfo *self) {
  delete self;
}

#endif  // !defined(QT_NO_TEXTHTMLPARSER)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_TEXTHTMLPARSER)

//  the QMetaType of QTextHtmlImporter::RowColSpanInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextHtmlImporter_RowColSpanInfo() {
  return new QMetaType(QMetaType::fromType<QTextHtmlImporter::RowColSpanInfo>());
}

#endif  // !defined(QT_NO_TEXTHTMLPARSER)
