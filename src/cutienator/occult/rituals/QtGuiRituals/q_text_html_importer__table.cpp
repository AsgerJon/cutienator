//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextdocumentfragment_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_TEXTHTMLPARSER)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qtextdocumentfragment_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QTextHtmlImporter::Table::Table()
extern "C" Q_DECL_EXPORT
QTextHtmlImporter::Table *ritual_ZN17QTextHtmlImporter5TableC1Ev() {
  return new QTextHtmlImporter::Table();
}

//  reads the data member bool QTextHtmlImporter::Table::isTextFrame
extern "C" Q_DECL_EXPORT
bool ritual_get_17QTextHtmlImporter5Table11isTextFrame(
    QTextHtmlImporter::Table *self) {
  return self->isTextFrame;
}

//  writes the data member bool QTextHtmlImporter::Table::isTextFrame
extern "C" Q_DECL_EXPORT
void ritual_set_17QTextHtmlImporter5Table11isTextFrame(
    QTextHtmlImporter::Table *self,
    bool value) {
  self->isTextFrame = value;
}

//  reads the data member int QTextHtmlImporter::Table::rows
extern "C" Q_DECL_EXPORT
int ritual_get_17QTextHtmlImporter5Table4rows(
    QTextHtmlImporter::Table *self) {
  return self->rows;
}

//  writes the data member int QTextHtmlImporter::Table::rows
extern "C" Q_DECL_EXPORT
void ritual_set_17QTextHtmlImporter5Table4rows(
    QTextHtmlImporter::Table *self,
    int value) {
  self->rows = value;
}

//  reads the data member int QTextHtmlImporter::Table::columns
extern "C" Q_DECL_EXPORT
int ritual_get_17QTextHtmlImporter5Table7columns(
    QTextHtmlImporter::Table *self) {
  return self->columns;
}

//  writes the data member int QTextHtmlImporter::Table::columns
extern "C" Q_DECL_EXPORT
void ritual_set_17QTextHtmlImporter5Table7columns(
    QTextHtmlImporter::Table *self,
    int value) {
  self->columns = value;
}

//  reads the data member int QTextHtmlImporter::Table::currentRow
extern "C" Q_DECL_EXPORT
int ritual_get_17QTextHtmlImporter5Table10currentRow(
    QTextHtmlImporter::Table *self) {
  return self->currentRow;
}

//  writes the data member int QTextHtmlImporter::Table::currentRow
extern "C" Q_DECL_EXPORT
void ritual_set_17QTextHtmlImporter5Table10currentRow(
    QTextHtmlImporter::Table *self,
    int value) {
  self->currentRow = value;
}

//  reads the data member int QTextHtmlImporter::Table::lastIndent
extern "C" Q_DECL_EXPORT
int ritual_get_17QTextHtmlImporter5Table10lastIndent(
    QTextHtmlImporter::Table *self) {
  return self->lastIndent;
}

//  writes the data member int QTextHtmlImporter::Table::lastIndent
extern "C" Q_DECL_EXPORT
void ritual_set_17QTextHtmlImporter5Table10lastIndent(
    QTextHtmlImporter::Table *self,
    int value) {
  self->lastIndent = value;
}

#endif  // !defined(QT_NO_TEXTHTMLPARSER)
